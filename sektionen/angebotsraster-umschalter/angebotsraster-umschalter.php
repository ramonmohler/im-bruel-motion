<?php
/**
 * Sektion «Angebotsraster mit Umschalter» – Figma 278:9294 (Desktop) / 278:9323 (Mobile) / 294:9971 (Wide)
 *
 * get_template_part( 'template-parts/sektionen/angebotsraster-umschalter', null, [
 *   'id'      => 'angebote',                  // eindeutig pro Seite (für Tab-IDs)
 *   'tag'     => 'Unsere Angebote',
 *   'titel'   => 'Für jede Lebenslage<br>der passende Platz.',
 *   'flaeche' => 'creme',
 *   'gruppen' => [
 *     [ 'titel' => 'Leben & Wohnen', 'angebote' => [
 *         [ 'titel' => 'Wohnen & Pflege', 'text' => 'Zimmer, Alltag und Pflege rund um die Uhr.', 'link' => '/wohnen/', 'bild' => 123 ],
 *         …
 *     ] ],
 *     [ 'titel' => 'Pflege & Betreuung', 'angebote' => [ … ] ],
 *   ],
 * ] );
 *
 * Tab-Markup entspricht der Komponente «Tabs» (data-ib-tabs). Die Panels sind direkt die Raster,
 * damit ib-motion die Kacheln ([data-ib-item]) beim Wechsel gestaffelt aus- und einblendet.
 * Reihenfolge im Raster = spaltenweise (Desktop links oben → links unten → rechts oben …).
 */
$a = wp_parse_args( $args ?? [], [
	'id'      => 'angebote',
	'tag'     => 'Unsere Angebote',
	'titel'   => 'Für jede Lebenslage<br>der passende Platz.',
	'flaeche' => 'creme',
	'gruppen' => [],
] );
$id = sanitize_html_class( $a['id'] );
?>
<section class="ib-sektion ib-s-angebote" data-flaeche="<?php echo esc_attr( $a['flaeche'] ); ?>">
	<header class="ib-kopf ib-kopf--zentriert" data-ib-stagger>
		<?php if ( $a['tag'] ) : ?><span class="ib-tag" data-ib-item><?php echo esc_html( $a['tag'] ); ?></span><?php endif; ?>
		<h2 class="ib-h2 ib-kopf__titel" data-ib-split><?php echo wp_kses( $a['titel'], [ 'br' => [] ] ); ?></h2>
	</header>
	<div class="ib-stack ib-stack--block" data-ib-tabs>
		<div class="ib-tabs__liste" role="tablist" aria-label="<?php echo esc_attr( $a['tag'] ); ?>" data-ib-reveal>
			<span class="ib-tabs__indikator" data-ib-tab-indikator aria-hidden="true"></span>
			<?php foreach ( $a['gruppen'] as $i => $g ) : ?>
				<button class="ib-tabs__tab" type="button" role="tab" id="<?php echo esc_attr( "{$id}-t{$i}" ); ?>" aria-controls="<?php echo esc_attr( "{$id}-p{$i}" ); ?>" aria-selected="<?php echo $i === 0 ? 'true' : 'false'; ?>"<?php echo $i ? ' tabindex="-1"' : ''; ?>><?php echo esc_html( $g['titel'] ); ?></button>
			<?php endforeach; ?>
		</div>
		<?php foreach ( $a['gruppen'] as $i => $g ) :
			$angebote = $g['angebote'] ?? [];
			$zeilen   = max( 1, (int) ceil( count( $angebote ) / 2 ) ); ?>
			<div class="ib-s-angebote__raster" role="tabpanel" id="<?php echo esc_attr( "{$id}-p{$i}" ); ?>" aria-labelledby="<?php echo esc_attr( "{$id}-t{$i}" ); ?>" style="--ib-zeilen: <?php echo (int) $zeilen; ?>" data-ib-stagger<?php echo $i ? ' hidden' : ''; ?>>
				<?php foreach ( $angebote as $o ) :
					$o = wp_parse_args( $o, [ 'titel' => '', 'text' => '', 'link' => '', 'bild' => 0 ] );
					$tag = $o['link'] ? 'a' : 'div'; ?>
					<<?php echo $tag; ?> class="ib-karte ib-karte--bild ib-s-angebote__kachel"<?php echo $o['link'] ? ' href="' . esc_url( $o['link'] ) . '" data-ib-hover' : ''; ?> data-ib-item>
						<span class="ib-karte__foto"><?php echo wp_get_attachment_image( $o['bild'], 'large', false, [ 'loading' => 'lazy', 'alt' => '', 'data-ib-hover-bild' => '' ] ); ?></span>
						<h3 class="ib-s-angebote__titel"><?php echo esc_html( $o['titel'] ); ?></h3>
						<?php if ( $o['text'] ) : ?><p class="ib-karte__text"><?php echo esc_html( $o['text'] ); ?></p><?php endif; ?>
					</<?php echo $tag; ?>>
				<?php endforeach; ?>
			</div>
		<?php endforeach; ?>
	</div>
</section>
