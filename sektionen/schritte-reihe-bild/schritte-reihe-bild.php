<?php
/**
 * Sektion «Schritte – Reihe mit Bild» (Figma 278:8424 / 278:8466 / 294:9857)
 *
 * get_template_part( 'template-parts/sektionen/schritte-reihe-bild', null, [
 *   'flaeche'  => 'creme-warm',                 // creme | creme-warm
 *   'tag'      => 'In 4 Schritten zum Eintritt',
 *   'titel'    => 'So einfach geht es.',
 *   'schritte' => [                              // 4 Schritte empfohlen
 *     [ 'bild' => 123, 'titel' => 'Beraten lassen', 'text' => 'Rufen Sie uns an …' ],
 *   ],
 *   'button'   => [ 'label' => 'Besichtigung vereinbaren', 'url' => '/kontakt/' ], // leer = kein Button
 * ] );
 */
$a = wp_parse_args( $args ?? [], [
	'flaeche'  => 'creme-warm',
	'tag'      => '',
	'titel'    => '',
	'schritte' => [],
	'button'   => [],
] );
?>
<section class="ib-sektion ib-s-schritte" data-flaeche="<?php echo esc_attr( $a['flaeche'] ); ?>">
	<?php get_template_part( 'template-parts/komponenten/sektionskopf', null, [ 'tag' => $a['tag'], 'titel' => $a['titel'], 'zentriert' => true ] ); ?>

	<ol class="ib-s-schritte__liste" role="list" data-ib-stagger>
		<?php foreach ( $a['schritte'] as $i => $s ) : ?>
			<li class="ib-s-schritte__schritt" data-ib-item>
				<div class="ib-bild ib-s-schritte__bild">
					<?php echo wp_get_attachment_image( $s['bild'] ?? 0, 'medium_large', false, [ 'loading' => 'lazy', 'alt' => '', 'data-ib-parallax' => '' ] ); ?>
					<span class="ib-s-schritte__nummer" data-ib-reveal="scale" aria-hidden="true"><?php echo esc_html( $i + 1 ); ?></span>
				</div>
				<div class="ib-s-schritte__text">
					<h3 class="ib-s-schritte__titel"><span class="ib-sr-only"><?php echo esc_html( sprintf( 'Schritt %d: ', $i + 1 ) ); ?></span><?php echo esc_html( $s['titel'] ?? '' ); ?></h3>
					<p class="ib-s-schritte__beschreibung"><?php echo esc_html( $s['text'] ?? '' ); ?></p>
				</div>
			</li>
		<?php endforeach; ?>
	</ol>

	<?php if ( ! empty( $a['button']['label'] ) ) : ?>
		<div data-ib-reveal>
			<?php get_template_part( 'template-parts/komponenten/button', null, [ 'label' => $a['button']['label'], 'url' => $a['button']['url'] ?? '#' ] ); ?>
		</div>
	<?php endif; ?>
</section>
