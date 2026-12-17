<?php
// Usmjerivač za PHP ugrađeni poslužitelj (samo lokalni spike): statičke datoteke izravno, ostalo kroz WordPress.
$put = __DIR__ . '/wp' . parse_url( $_SERVER['REQUEST_URI'], PHP_URL_PATH );
if ( is_file( $put ) && ! str_ends_with( $put, '.php' ) ) { return false; }
if ( is_file( $put ) && str_ends_with( $put, '.php' ) ) { chdir( dirname( $put ) ); require $put; return; }
chdir( __DIR__ . '/wp' );
require __DIR__ . '/wp/index.php';
