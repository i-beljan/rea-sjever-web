<?php
// Unosi jedan primjer dokumenta javne nabave (struktura, ne stvarni sadržaj).
if ( PHP_SAPI !== 'cli' ) { exit; }
$_SERVER['HTTP_HOST'] = 'localhost:8881'; $_SERVER['REQUEST_URI'] = '/';
require __DIR__ . '/wp/wp-load.php';
wp_set_current_user( 1 );
if ( get_page_by_path( 'primjer-plan-nabave', OBJECT, 'dokument' ) ) { exit( "postoji\n" ); }
$id = wp_insert_post( [ 'post_type' => 'dokument', 'post_status' => 'publish', 'post_title' => 'Plan nabave (PRIMJER – spike)', 'post_name' => 'primjer-plan-nabave',
	'post_excerpt' => 'Primjer strukture zapisa; nije stvarni dokument.', 'meta_input' => [ 'rea_godina' => 2026, 'rea_datum_objave' => '2026-01-15' ] ] );
wp_set_object_terms( $id, 'Javna nabava', 'vrsta_dokumenta' );
if ( function_exists( 'pll_set_post_language' ) ) { pll_set_post_language( $id, 'hr' ); }
echo "dokument $id\n";
