<?php
/**
 * Sektion «Bildreihe» – Figma 278:9049 (Desktop) / 278:9068 (Mobile) / 294:9926 (Wide)
 *
 * get_template_part( 'template-parts/sektionen/bildreihe', null, [
 *   'tag'      => 'Warum Im Brüel',
 *   'titel'    => 'Im Brüel geht es nicht um schnelle Lösungen. …',
 *   'bilder'   => [ 11, 12, 13, 14, 15 ],   // genau 5 Attachment-IDs: aussen, mitte-links, Mitte, mitte-rechts, aussen
 *   'button'   => [ 'label' => 'Mehr über uns', 'url' => '/ueber-uns/' ],   // leer = kein Button
 *   'flaeche'  => 'creme',
 * ] );
 *
 * Grössen nach Position (klein – mittel – gross – mittel – klein). Mobil sind die beiden
 * äusseren Bilder ausgeblendet; data-ib-faecher animiert nur sichtbare Bilder.
 */
$a = wp_parse_args( $args ?? [], [
	'tag'     => 'Warum Im Brüel',
	'titel'   => '',
	'bilder'  => [],
	'button'  => [ 'label' => 'Mehr über uns', 'url' => '#' ],
	'flaeche' => 'creme',
] );
$groessen = [ 'klein', 'mittel', 'gross', 'mittel', 'klein' ];
?>
<section class="ib-sektion ib-s-bildreihe" data-flaeche="<?php echo esc_attr( $a['flaeche'] ); ?>">
	<?php get_template_part( 'template-parts/komponenten/sektionskopf', null, [ 'tag' => $a['tag'], 'titel' => $a['titel'], 'zentriert' => true ] ); ?>
	<div class="ib-s-bildreihe__reihe" data-ib-faecher>
		<?php foreach ( array_slice( $a['bilder'], 0, 5 ) as $i => $bild ) : ?>
			<div class="ib-bild ib-s-bildreihe__bild ib-s-bildreihe__bild--<?php echo esc_attr( $groessen[ $i ] ); ?>">
				<?php echo wp_get_attachment_image( $bild, 'medium_large', false, [ 'loading' => 'lazy', 'alt' => '', 'data-ib-parallax' => '' ] ); ?>
			</div>
		<?php endforeach; ?>
	</div>
	<?php if ( ! empty( $a['button']['label'] ) ) : ?>
		<div data-ib-reveal><?php get_template_part( 'template-parts/komponenten/button', null, $a['button'] ); ?></div>
	<?php endif; ?>
</section>
