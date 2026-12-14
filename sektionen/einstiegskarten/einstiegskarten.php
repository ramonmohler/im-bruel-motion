<?php
/**
 * Sektion «Einstiegskarten» – Figma 278:9126 (Desktop) / 278:9141 (Mobile) / 294:9935 (Wide)
 *
 * get_template_part( 'template-parts/sektionen/einstiegskarten', null, [
 *   'tag'     => 'Unterstützung finden',
 *   'titel'   => 'Wie können wir Ihnen helfen?',
 *   'flaeche' => 'creme-warm',               // creme | creme-warm
 *   'karten'  => [
 *     [ 'titel' => 'Ich suche einen Platz für mich', 'text' => '…', 'link' => '/wohnen/', 'link_label' => 'Mehr erfahren' ],
 *     …
 *   ],
 * ] );
 *
 * Eigene Karten-Markup statt Komponente «Karte»: Titel und Text stehen in einer Gruppe
 * (Abstand 12 px) und mobil wird nur Titel + Pfeil gezeigt. Klassen = .ib-karte--text.
 */
$a = wp_parse_args( $args ?? [], [
	'tag'     => 'Unterstützung finden',
	'titel'   => 'Wie können wir Ihnen helfen?',
	'flaeche' => 'creme-warm',
	'karten'  => [],
] );
?>
<section class="ib-sektion ib-s-einstieg" data-flaeche="<?php echo esc_attr( $a['flaeche'] ); ?>">
	<?php get_template_part( 'template-parts/komponenten/sektionskopf', null, [ 'tag' => $a['tag'], 'titel' => $a['titel'], 'zentriert' => true ] ); ?>
	<div class="ib-s-einstieg__karten" data-ib-stagger>
		<?php foreach ( $a['karten'] as $k ) :
			$k = wp_parse_args( $k, [ 'titel' => '', 'text' => '', 'link' => '#', 'link_label' => 'Mehr erfahren' ] ); ?>
			<a class="ib-karte ib-karte--text ib-s-einstieg__karte" href="<?php echo esc_url( $k['link'] ); ?>" data-ib-hover data-ib-item>
				<div class="ib-s-einstieg__inhalt">
					<h3 class="ib-karte__titel"><?php echo esc_html( $k['titel'] ); ?></h3>
					<?php if ( $k['text'] ) : ?><p class="ib-karte__text"><?php echo esc_html( $k['text'] ); ?></p><?php endif; ?>
				</div>
				<span class="ib-karte__link">
					<span class="ib-s-einstieg__link-text"><?php echo esc_html( $k['link_label'] ); ?></span>
					<span data-ib-hover-pfeil><?php ib_icon( 'pfeil-rechts' ); ?></span>
				</span>
			</a>
		<?php endforeach; ?>
	</div>
</section>
