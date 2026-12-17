<?php
/**
 * Envoi des demandes de devis du site haack-rudy.fr (hébergement o2switch).
 * - Reçoit le formulaire de contact.html (POST), vérifie les champs,
 *   bloque les robots (champ piège + délai minimal) et envoie un e-mail.
 * - Répond en JSON si la requête vient du JavaScript, sinon redirige.
 * Aucune donnée n'est enregistrée sur le serveur.
 */

const DESTINATAIRE = 'geradrudy@gmail.com';
const EXPEDITEUR   = 'site@haack-rudy.fr';      // adresse du domaine (SPF/DKIM o2switch)
const NOM_EXPED    = 'Site haack-rudy.fr';
const TYPES = ['Plaquiste / isolation', 'Bandes & joints', 'Peinture intérieure', 'Rénovation complète', 'Autre'];

header('X-Robots-Tag: noindex');
$ajax = (($_SERVER['HTTP_X_REQUESTED_WITH'] ?? '') === 'fetch');

function repondre(bool $ok, string $message, int $code = 200): void {
    global $ajax;
    if ($ajax) {
        http_response_code($code);
        header('Content-Type: application/json; charset=utf-8');
        echo json_encode(['ok' => $ok, 'message' => $message], JSON_UNESCAPED_UNICODE);
    } else {
        header('Location: /contact.html?envoi=' . ($ok ? 'ok' : 'erreur') . '#quote', true, 303);
    }
    exit;
}

if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') {
    header('Location: /contact.html', true, 302);
    exit;
}

// Nettoyage : texte sur une ligne (aucun retour à la ligne possible dans les en-têtes)
function ligne(string $cle, int $max): string {
    $v = trim((string)($_POST[$cle] ?? ''));
    $v = preg_replace('/[\r\n\t\x00-\x1F\x7F]+/u', ' ', $v);
    return mb_substr($v, 0, $max, 'UTF-8');
}

$nom     = ligne('nom', 80);
$tel     = ligne('tel', 30);
$email   = ligne('email', 120);
$commune = ligne('commune', 80);
$type    = ligne('type', 40);
$msg     = mb_substr(trim(str_replace("\r", '', (string)($_POST['msg'] ?? ''))), 0, 4000, 'UTF-8');

// Anti-robots : champ piège invisible rempli, ou formulaire envoyé en moins de 3 secondes
$piege = trim((string)($_POST['site_web'] ?? ''));
$t0    = (int)($_POST['t'] ?? 0);
if ($piege !== '' || ($t0 > 0 && (time() * 1000 - $t0) < 3000)) {
    repondre(true, 'Merci, votre demande a bien été envoyée.');   // on ne prévient pas le robot
}

// Validation
if ($nom === '' || $commune === '') {
    repondre(false, 'Merci d’indiquer votre nom et votre commune.', 422);
}
$chiffres = preg_replace('/\D+/', '', $tel);
if (strlen($chiffres) < 9 || strlen($chiffres) > 15) {
    repondre(false, 'Merci d’indiquer un numéro de téléphone valide.', 422);
}
if ($email !== '' && !filter_var($email, FILTER_VALIDATE_EMAIL)) {
    repondre(false, 'L’adresse e-mail semble incorrecte (elle est facultative).', 422);
}
if (!in_array($type, TYPES, true)) {
    $type = 'Autre';
}

// Composition de l'e-mail
$objet = "[Site web] Demande de devis – $type – $commune";
$corps = "Nouvelle demande de devis reçue depuis le site haack-rudy.fr\n"
       . "------------------------------------------------------------\n\n"
       . "Nom       : $nom\n"
       . "Téléphone : $tel\n"
       . "E-mail    : " . ($email !== '' ? $email : '(non renseigné)') . "\n"
       . "Commune   : $commune\n"
       . "Travaux   : $type\n\n"
       . "Projet :\n" . ($msg !== '' ? $msg : '(aucun détail)') . "\n\n"
       . "------------------------------------------------------------\n"
       . "Envoyé le " . date('d/m/Y à H:i') . "\n"
       . ($email !== '' ? "Répondre à cet e-mail écrit directement au client.\n" : "Le client n'a pas laissé d'e-mail : rappelez-le au $tel.\n");

$enc = fn(string $s) => '=?UTF-8?B?' . base64_encode($s) . '?=';
$entetes = [
    'From: ' . $enc(NOM_EXPED) . ' <' . EXPEDITEUR . '>',
    'MIME-Version: 1.0',
    'Content-Type: text/plain; charset=UTF-8',
    'Content-Transfer-Encoding: 8bit',
    'X-Mailer: haack-rudy.fr',
];
if ($email !== '') {
    $entetes[] = 'Reply-To: ' . $enc($nom) . ' <' . $email . '>';
}

$envoye = mail(DESTINATAIRE, $enc($objet), $corps, implode("\r\n", $entetes), '-f' . EXPEDITEUR);

if ($envoye) {
    repondre(true, 'Merci ' . $nom . ', votre demande a bien été envoyée. Rudy vous recontacte rapidement.');
}
repondre(false, 'L’envoi a échoué. Appelez directement le 06 74 77 61 06.', 500);
