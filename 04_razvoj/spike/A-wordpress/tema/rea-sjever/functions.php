<?php
// Spike: samo mali CSS za poveznicu "preskoči" i fokus. Bez jQueryja, bez skripti trećih strana.
add_action( 'wp_enqueue_scripts', function () {
	wp_register_style( 'rea-sjever', false );
	wp_enqueue_style( 'rea-sjever' );
	wp_add_inline_style( 'rea-sjever', '.rea-preskoci{position:absolute;left:-9999px}.rea-preskoci:focus{left:1rem;top:1rem;background:#fff;padding:.5rem 1rem;z-index:10}.rea-zaglavlje{padding-block:1rem;border-bottom:4px solid #7FBE41}:where(a,button):focus-visible{outline:3px solid #02528A;outline-offset:2px}' );
} );
