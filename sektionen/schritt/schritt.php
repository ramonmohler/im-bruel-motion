<?php
/**
 * Sektion «Schritt» (Figma 283:10348 / 276:9489 / 294:9774)
 * Ein nummerierter Schritt; mehrere Schritte = Sektion mehrmals einsetzen (Bild abwechselnd links/rechts).
 *
 * get_template_part( 'template-parts/sektionen/schritt', null, [
 *   'nummer'  => 1,
 *   'von'     => 4,                       // Tag «Schritt 1 von 4» (0 = kein Tag)
 *   'bild'    => 123,                     // Attachment-ID
 *   'seite'   => 'links',                 // Bild links | rechts (Figma-Prop «Bild»)
 *   'flaeche' => '',                      // leer = automatisch: links → creme-warm, rechts → creme
 *   'titel'   => 'Beraten lassen.',
 *   'text'    => 'Rufen Sie uns an …',
 *   'punkte'  => [ 'Telefon 061 756 33 44', 'Kostenlos und unverbindlich' ],
 *   'button'  => [ 'label' => 'Beratung vereinbaren', 'url' => '/kontakt/' ], // leer = «Button anzeigen» aus
 * ] );
 */
$a = wp_parse_args( $args ?? [], [
	'nummer'  => 1,
	'von'     => 0,
	'bild'    => 0,
	'seite'   => 'links',
	'flaeche' => '',
	'titel'   => '',
	'text'    => '',
	'punkte'  => [],
	'button'  => [],
] );
$rechts  = $a['seite'] === 'rechts';
$flaeche = $a['flaeche'] ?: ( $rechts ? 'creme' : 'creme-warm' );
?>
<section class="ib-sektion ib-s-schritt<?php echo $rechts ? ' ib-s-schritt--rechts' : ''; ?>" data-flaeche="<?php echo esc_attr( $flaeche ); ?>">
	<div class="ib-s-schritt__inhalt">
		<div class="ib-bild ib-s-schritt__bild" data-ib-reveal="<?php echo $rechts ? 'rechts' : 'links'; ?>">
			<?php echo wp_get_attachment_image( $a['bild'], 'large', false, [ 'loading' => 'lazy', 'alt' => '', 'data-ib-parallax' => '' ] ); ?>
		</div>
		<div class="ib-s-schritt__text">
			<div class="ib-s-schritt__kopf" data-ib-reveal>
				<span class="ib-s-schritt__nummer" aria-hidden="true"><?php echo esc_html( $a['nummer'] ); ?></span>
				<?php if ( $a['von'] ) : ?>
					<span class="ib-tag"><?php echo esc_html( sprintf( 'Schritt %d von %d', $a['nummer'], $a['von'] ) ); ?></span>
				<?php endif; ?>
			</div>
			<h2 class="ib-h2" data-ib-split><?php echo esc_html( $a['titel'] ); ?></h2>
			<?php if ( $a['text'] ) : ?><p class="ib-body" data-ib-reveal><?php echo wp_kses_post( $a['text'] ); ?></p><?php endif; ?>
			<?php if ( $a['punkte'] ) get_template_part( 'template-parts/komponenten/aufzaehlung', null, [ 'punkte' => $a['punkte'] ] ); ?>
			<?php if ( ! empty( $a['button']['label'] ) ) : ?>
				<div data-ib-reveal><?php get_template_part( 'template-parts/komponenten/button', null, [ 'label' => $a['button']['label'], 'url' => $a['button']['url'] ?? '#' ] ); ?></div>
			<?php endif; ?>
		</div>
	</div>
</section>
