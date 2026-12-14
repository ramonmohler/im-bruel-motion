<?php
/**
 * Sektion «Karten – nur Text» – Figma 276:7157 (Desktop) / 276:7175 (Mobile) / 294:10282 (Wide)
 *
 * get_template_part( 'template-parts/sektionen/karten-nur-text', null, [
 *   'tag'     => 'Wohnbereiche',
 *   'titel'   => 'Drei Wohnbereiche,<br>ein Zuhause.',   // <br> = Umbruch nur ab Desktop
 *   'text'    => 'Pflege und Betreuung sind …',
 *   'flaeche' => 'creme-warm',
 *   'karten'  => [ [ 'titel' => 'Allegra', 'text' => '…' ], … ],
 * ] );
 *
 * Kopf mit eigenem Markup (gleiche Klassen wie Komponente «Sektionskopf»), weil der Titel
 * einen festen Umbruch braucht, der mobil entfällt. Karten = Komponente «Karte» Typ Text ohne Link.
 */
$a = wp_parse_args( $args ?? [], [
	'tag'     => 'Wohnbereiche',
	'titel'   => 'Drei Wohnbereiche,<br>ein Zuhause.',
	'text'    => '',
	'flaeche' => 'creme-warm',
	'karten'  => [],
] );
$titel = str_replace( '<br>', '<br class="ib-s-nurtext__umbruch">', wp_kses( $a['titel'], [ 'br' => [] ] ) );
?>
<section class="ib-sektion ib-s-nurtext" data-flaeche="<?php echo esc_attr( $a['flaeche'] ); ?>">
	<header class="ib-kopf ib-kopf--zentriert" data-ib-stagger>
		<?php if ( $a['tag'] ) : ?><span class="ib-tag" data-ib-item><?php echo esc_html( $a['tag'] ); ?></span><?php endif; ?>
		<h2 class="ib-h2 ib-kopf__titel" data-ib-split><?php echo $titel; // bereits gefiltert ?></h2>
		<?php if ( $a['text'] ) : ?><p class="ib-body ib-kopf__text" data-ib-item><?php echo wp_kses_post( $a['text'] ); ?></p><?php endif; ?>
	</header>
	<div class="ib-s-nurtext__karten" data-ib-stagger>
		<?php foreach ( $a['karten'] as $k ) {
			get_template_part( 'template-parts/komponenten/karte', null, [ 'typ' => 'text', 'titel' => $k['titel'] ?? '', 'text' => $k['text'] ?? '' ] );
		} ?>
	</div>
</section>
