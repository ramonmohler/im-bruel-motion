<?php
/**
 * Sektion «Karten-Raster mit Tabs und Detail» – Figma 278:11234 (Desktop) / 278:11279 (Mobile) / 294:10066 (Wide)
 *
 * get_template_part( 'template-parts/sektionen/karten-raster-tabs-detail', null, [
 *   'id'      => 'zimmer',
 *   'tag'     => 'Ihr Zimmer',
 *   'titel'   => 'Hell, ruhig und<br>ganz Ihres.',     // <br> = Umbruch nur ab Desktop
 *   'detail'  => 'Ausstattungsdetails pro Zimmerkategorie bitte durch «Im Brüel» bestätigen lassen.',
 *   'flaeche' => 'creme-warm',
 *   'tabs'    => [
 *     [ 'titel' => 'Haupthaus', 'karten' => [ [ 'titel' => 'Grosser Balkon', 'text' => '…' ], … ] ],
 *     [ 'titel' => 'Villa Theresa', 'karten' => [ … ] ],
 *   ],
 * ] );
 *
 * Tab-Markup = Komponente «Tabs»; die Panels sind direkt die Raster (Karten = data-ib-item,
 * kommen aus der Komponente «Karte» Typ Merkmal).
 */
$a = wp_parse_args( $args ?? [], [
	'id'      => 'zimmer',
	'tag'     => 'Ihr Zimmer',
	'titel'   => 'Hell, ruhig und<br>ganz Ihres.',
	'detail'  => '',
	'flaeche' => 'creme-warm',
	'tabs'    => [],
] );
$id    = sanitize_html_class( $a['id'] );
$titel = str_replace( '<br>', '<br class="ib-s-zimmer__umbruch">', wp_kses( $a['titel'], [ 'br' => [] ] ) );
?>
<section class="ib-sektion ib-s-zimmer" data-flaeche="<?php echo esc_attr( $a['flaeche'] ); ?>">
	<header class="ib-kopf ib-kopf--zentriert" data-ib-stagger>
		<?php if ( $a['tag'] ) : ?><span class="ib-tag" data-ib-item><?php echo esc_html( $a['tag'] ); ?></span><?php endif; ?>
		<h2 class="ib-h2 ib-kopf__titel" data-ib-split><?php echo $titel; // bereits gefiltert ?></h2>
	</header>
	<div class="ib-stack ib-stack--block" data-ib-tabs>
		<div class="ib-tabs__liste" role="tablist" aria-label="<?php echo esc_attr( $a['tag'] ); ?>" data-ib-reveal>
			<span class="ib-tabs__indikator" data-ib-tab-indikator aria-hidden="true"></span>
			<?php foreach ( $a['tabs'] as $i => $t ) : ?>
				<button class="ib-tabs__tab" type="button" role="tab" id="<?php echo esc_attr( "{$id}-t{$i}" ); ?>" aria-controls="<?php echo esc_attr( "{$id}-p{$i}" ); ?>" aria-selected="<?php echo $i === 0 ? 'true' : 'false'; ?>"<?php echo $i ? ' tabindex="-1"' : ''; ?>><?php echo esc_html( $t['titel'] ); ?></button>
			<?php endforeach; ?>
		</div>
		<?php foreach ( $a['tabs'] as $i => $t ) : ?>
			<div class="ib-s-zimmer__raster" role="tabpanel" id="<?php echo esc_attr( "{$id}-p{$i}" ); ?>" aria-labelledby="<?php echo esc_attr( "{$id}-t{$i}" ); ?>" data-ib-stagger<?php echo $i ? ' hidden' : ''; ?>>
				<?php foreach ( $t['karten'] ?? [] as $k ) {
					get_template_part( 'template-parts/komponenten/karte', null, [ 'typ' => 'merkmal', 'titel' => $k['titel'] ?? '', 'text' => $k['text'] ?? '' ] );
				} ?>
			</div>
		<?php endforeach; ?>
	</div>
	<?php if ( $a['detail'] ) : ?><p class="ib-s-zimmer__detail" data-ib-reveal><?php echo wp_kses_post( $a['detail'] ); ?></p><?php endif; ?>
</section>
