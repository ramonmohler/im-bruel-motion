<?php
/**
 * Sektion «Karten – Reihe» – Figma 276:7118 (Desktop) / 276:7139 (Mobile) / 294:10276 (Wide)
 *
 * get_template_part( 'template-parts/sektionen/karten-reihe', null, [
 *   'tag'     => 'Für Angehörige',
 *   'titel'   => 'Sie sind Teil unseres Alltags.',
 *   'text'    => 'Angehörige sind uns herzlich willkommen – …',
 *   'flaeche' => 'creme-warm',
 *   'karten'  => [   // Args wie Komponente «Karte» (typ, titel, text, link, link_label, bild …)
 *     [ 'typ' => 'text', 'titel' => 'Gespräch & Beratung', 'text' => '…', 'link' => '/kontakt/', 'link_label' => 'Gespräch vereinbaren' ],
 *   ],
 * ] );
 */
$a = wp_parse_args( $args ?? [], [
	'tag'     => 'Für Angehörige',
	'titel'   => 'Sie sind Teil unseres Alltags.',
	'text'    => '',
	'flaeche' => 'creme-warm',
	'karten'  => [],
] );
?>
<section class="ib-sektion ib-s-kartenreihe" data-flaeche="<?php echo esc_attr( $a['flaeche'] ); ?>">
	<?php get_template_part( 'template-parts/komponenten/sektionskopf', null, [ 'tag' => $a['tag'], 'titel' => $a['titel'], 'text' => $a['text'], 'zentriert' => true ] ); ?>
	<div class="ib-s-kartenreihe__karten" data-ib-stagger>
		<?php foreach ( $a['karten'] as $karte ) {
			get_template_part( 'template-parts/komponenten/karte', null, $karte );
		} ?>
	</div>
</section>
