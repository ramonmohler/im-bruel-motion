<?php
/**
 * Sektion «Kostenrechnung – mit Aktionen» (Figma 278:8257 / 278:8299 / 294:9841)
 *
 * get_template_part( 'template-parts/sektionen/kostenrechnung-aktionen', null, [
 *   'flaeche' => 'creme',
 *   'tag'     => 'Was kostet es?',
 *   'titel'   => 'Transparente Kosten – auf einen Blick.',
 *   'text'    => 'Ein Platz im Brüel setzt sich aus drei Teilen zusammen. …',
 *   'teile'   => [
 *     // 'betrag' optional (Zahl ohne Formatierung) → zählt hoch; 'praefix'/'suffix' z. B. 'CHF ' / '.–'
 *     [ 'label' => 'Teil 1', 'titel' => 'Pension', 'text' => 'Zimmer, Mahlzeiten, Reinigung und Wäsche' ],
 *   ],
 *   'total'   => [ 'label' => 'Total', 'titel' => 'Ihre Tagestaxe', 'text' => 'Alle Beträge finden Sie im aktuellen Tarifblatt.' ],
 *   'button'  => [ 'label' => 'Tarifblatt 2026 (PDF)', 'url' => wp_get_attachment_url( 456 ) ],
 *   'link'    => [ 'label' => 'Finanzierung & Unterstützung', 'url' => '/finanzierung/' ],
 * ] );
 * Rechenzeichen: zwischen den Teilen «+», vor dem Total «=».
 */
$a = wp_parse_args( $args ?? [], [
	'flaeche' => 'creme',
	'tag'     => '',
	'titel'   => '',
	'text'    => '',
	'teile'   => [],
	'total'   => [],
	'button'  => [],
	'link'    => [],
] );

$betrag = function ( $t ) {
	if ( ! isset( $t['betrag'] ) || $t['betrag'] === '' ) return;
	$p = $t['praefix'] ?? 'CHF ';
	$s = $t['suffix'] ?? '.–';
	printf(
		'<p class="ib-s-kosten__betrag" data-ib-zahl="%1$s" data-praefix="%2$s" data-suffix="%3$s">%2$s%1$s%3$s</p>',
		esc_attr( $t['betrag'] ), esc_attr( $p ), esc_attr( $s )
	);
};
?>
<section class="ib-sektion ib-s-kosten" data-flaeche="<?php echo esc_attr( $a['flaeche'] ); ?>">
	<?php get_template_part( 'template-parts/komponenten/sektionskopf', null, [ 'tag' => $a['tag'], 'titel' => $a['titel'], 'text' => $a['text'], 'zentriert' => true ] ); ?>

	<div class="ib-s-kosten__uebersicht" data-ib-stagger>
		<?php foreach ( $a['teile'] as $i => $t ) : ?>
			<?php if ( $i ) : ?><span class="ib-s-kosten__zeichen" data-ib-reveal="scale" aria-hidden="true">+</span><?php endif; ?>
			<div class="ib-karte ib-karte--kostenteil" data-ib-item>
				<?php if ( ! empty( $t['label'] ) ) : ?><span class="ib-tag"><?php echo esc_html( $t['label'] ); ?></span><?php endif; ?>
				<h3 class="ib-karte__titel"><?php echo esc_html( $t['titel'] ?? '' ); ?></h3>
				<?php $betrag( $t ); ?>
				<?php if ( ! empty( $t['text'] ) ) : ?><p class="ib-karte__text"><?php echo esc_html( $t['text'] ); ?></p><?php endif; ?>
			</div>
		<?php endforeach; ?>

		<?php if ( $a['total'] ) : $t = $a['total']; ?>
			<span class="ib-s-kosten__zeichen" data-ib-reveal="scale" aria-hidden="true">=</span>
			<div class="ib-karte ib-karte--kostenteil ib-s-kosten__total" data-ib-item>
				<?php if ( ! empty( $t['label'] ) ) : ?><span class="ib-tag ib-tag--invers"><?php echo esc_html( $t['label'] ); ?></span><?php endif; ?>
				<h3 class="ib-karte__titel"><?php echo esc_html( $t['titel'] ?? '' ); ?></h3>
				<?php $betrag( $t ); ?>
				<?php if ( ! empty( $t['text'] ) ) : ?><p class="ib-karte__text"><?php echo esc_html( $t['text'] ); ?></p><?php endif; ?>
			</div>
		<?php endif; ?>
	</div>

	<?php if ( ! empty( $a['button']['label'] ) || ! empty( $a['link']['label'] ) ) : ?>
		<div class="ib-s-kosten__aktionen" data-ib-reveal>
			<?php if ( ! empty( $a['button']['label'] ) ) get_template_part( 'template-parts/komponenten/button', null, [ 'label' => $a['button']['label'], 'url' => $a['button']['url'] ?? '#' ] ); ?>
			<?php if ( ! empty( $a['link']['label'] ) ) : ?>
				<a class="ib-s-kosten__link" href="<?php echo esc_url( $a['link']['url'] ?? '#' ); ?>"><?php echo esc_html( $a['link']['label'] ); ?> <span aria-hidden="true">→</span></a>
			<?php endif; ?>
		</div>
	<?php endif; ?>
</section>
