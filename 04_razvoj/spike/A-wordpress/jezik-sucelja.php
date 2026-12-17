<?php
// Instalira hrvatski paket prijevoda jezgre i Polylanga (downloads.wordpress.org) i postavlja HR sučelje.
if ( PHP_SAPI !== 'cli' ) { exit; }
$_SERVER['HTTP_HOST'] = 'localhost:8881'; $_SERVER['REQUEST_URI'] = '/';
require __DIR__ . '/wp/wp-load.php';
require_once ABSPATH . 'wp-admin/includes/admin.php';
require_once ABSPATH . 'wp-admin/includes/translation-install.php';
$r = wp_download_language_pack( 'hr' );
echo 'jezgra hr: ' . var_export( $r, true ) . "\n";
update_option( 'WPLANG', 'hr' );
require_once ABSPATH . 'wp-admin/includes/class-wp-upgrader.php';
wp_clean_update_cache(); wp_update_plugins();
$t = wp_get_translation_updates();
$up = new Language_Pack_Upgrader( new Automatic_Upgrader_Skin() );
$rez = $up->bulk_upgrade( $t );
echo 'prijevodi dodataka/teme: ' . count( $t ) . "\n";
