<?php
/**
 * Sektion «Bildreihe mit Text» – Figma 275:5155 (Desktop) / 275:5184 (Mobile) / 294:10164 (Wide)
 *
 * get_template_part( 'template-parts/sektionen/bildreihe-text', null, [
 *   'tag'      => 'Ein Tag im Brüel',
 *   'titel'    => 'Der Tag gehört Ihnen.',
 *   'text'     => 'Frühstück in Ruhe, am Vormittag Gedächtnistraining …',
 *   'eintraege' => [   // genau 5: aussen, mitte-links, Mitte, mitte-rechts, aussen
 *     [ 'bild' => 21, 'zeit' => '08.00', 'text' => 'Frühstück in Ruhe' ],
 *     …
 *   ],
 *   'button'   => [ 'label' => 'Geschichten aus dem Alltag', 'url' => '/alltag/' ],   // leer = «Button anzeigen» aus
 *   'flaeche'  => 'creme',
 * ] );
 *
 * Kopf mit eigenem Markup (Klassen wie «Sektionskopf»), weil der Einleitungstext
 * data-ib-woerter statt data-ib-item bekommt. Mobil sind die äusseren Einträge ausgeblendet.
 */
$a = wp_parse_args( $args ?? [], [
	'tag'       => 'Ein Tag im Brüel',
	'titel'     => 'Der Tag gehört Ihnen.',
	'text'      => '',
	'eintraege' => [],
	'button'    => [ 'label' => 'Geschichten aus dem Alltag', 'url' => '#' ],
	'flaeche'   => 'creme',
] );
$groessen = [ 'klein', 'mittel', 'gross', 'mittel', 'klein' ];
?>
<section class="ib-sektion ib-s-tagesablauf" data-flaeche="<?php echo esc_attr( $a['flaeche'] ); ?>">
	<header class="ib-kopf ib-kopf--zentriert" data-ib-stagger>
		<?php if ( $a['tag'] ) : ?><span class="ib-tag" data-ib-item><?php echo esc_html( $a['tag'] ); ?></span><?php endif; ?>
		<h2 class="ib-h2 ib-kopf__titel" data-ib-split><?php echo esc_html( $a['titel'] ); ?></h2>
		<?php if ( $a['text'] ) : ?><p class="ib-body ib-kopf__text" data-ib-woerter><?php echo wp_kses_post( $a['text'] ); ?></p><?php endif; ?>
	</header>
	<div class="ib-s-tagesablauf__reihe" data-ib-faecher>
		<?php foreach ( array_slice( $a['eintraege'], 0, 5 ) as $i => $e ) :
			$e = wp_parse_args( $e, [ 'bild' => 0, 'zeit' => '', 'text' => '' ] ); ?>
			<figure class="ib-s-tagesablauf__eintrag ib-s-tagesablauf__eintrag--<?php echo esc_attr( $groessen[ $i ] ); ?>">
				<?php if ( $e['bild'] ) : ?>
					<div class="ib-bild"><?php echo wp_get_attachment_image( $e['bild'], 'medium_large', false, [ 'loading' => 'lazy', 'alt' => '', 'data-ib-parallax' => '' ] ); ?></div>
				<?php endif; ?>
				<?php if ( $e['zeit'] || $e['text'] ) : ?>
					<figcaption class="ib-s-tagesablauf__unterschrift">
						<?php if ( $e['zeit'] ) : ?><span class="ib-s-tagesablauf__zeit"><?php echo esc_html( $e['zeit'] ); ?></span><?php endif; ?>
						<?php if ( $e['text'] ) : ?><span class="ib-s-tagesablauf__text"><?php echo esc_html( $e['text'] ); ?></span><?php endif; ?>
					</figcaption>
				<?php endif; ?>
			</figure>
		<?php endforeach; ?>
	</div>
	<?php if ( ! empty( $a['button']['label'] ) ) : ?>
		<div data-ib-reveal><?php get_template_part( 'template-parts/komponenten/button', null, $a['button'] ); ?></div>
	<?php endif; ?>
</section>
