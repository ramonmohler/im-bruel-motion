<?php
/**
 * Sektion «Kostenrechnung – mit Tabs» (Figma 278:11407 / 278:11450 / 294:10081)
 * Tab-Logik = Tabs-Komponente (data-ib-tabs in ib-motion.js). Die Tab-Leiste ist hier
 * ausgeschrieben, weil Figma auf Mobile Kurzlabels zeigt (Prop 'kurz').
 *
 * get_template_part( 'template-parts/sektionen/kostenrechnung-tabs', null, [
 *   'id'      => 'tarife',
 *   'flaeche' => 'creme-warm',
 *   'tag'     => 'Tarife 2026',
 *   'titel'   => 'So setzt sich Ihr Tagestarif zusammen.',
 *   'tabs'    => [
 *     [
 *       'titel' => 'Daueraufenthalt', 'kurz' => 'Dauer',
 *       // Betrag: 'von' (Zahl) + optional 'bis' (Bereich), 'praefix', 'suffix' → zählt hoch
 *       'teile' => [ [ 'label' => 'Hotellerie', 'praefix' => 'ab CHF ', 'von' => 187, 'suffix' => '.–', 'text' => '…' ] ],
 *       'total' => [ 'label' => 'Tagestarif', 'praefix' => 'CHF ', 'von' => 220, 'bis' => 243, 'suffix' => '.–', 'text' => 'pro Tag, Einzelzimmer' ],
 *       'hinweis' => 'Einzelzimmer, je nach Pflegestufe …',
 *     ],
 *   ],
 * ] );
 */
$a = wp_parse_args( $args ?? [], [ 'id' => 'kostentabs', 'flaeche' => 'creme-warm', 'tag' => '', 'titel' => '', 'tabs' => [] ] );
$id = sanitize_html_class( $a['id'] );

/** Betrag als H3: «ab CHF 187.–» bzw. «CHF 220–243.–», Zahlen mit data-ib-zahl */
$betrag = function ( $t ) {
	$zahl = function ( $n ) { return sprintf( '<span data-ib-zahl="%1$s">%1$s</span>', esc_attr( $n ) ); };
	echo '<h3 class="ib-karte__titel">' . esc_html( $t['praefix'] ?? '' ) . $zahl( $t['von'] ?? 0 );
	if ( ! empty( $t['bis'] ) ) echo '–' . $zahl( $t['bis'] );
	echo esc_html( $t['suffix'] ?? '' ) . '</h3>';
};
?>
<section class="ib-sektion ib-s-kostentabs" data-flaeche="<?php echo esc_attr( $a['flaeche'] ); ?>">
	<?php get_template_part( 'template-parts/komponenten/sektionskopf', null, [ 'tag' => $a['tag'], 'titel' => $a['titel'], 'zentriert' => true ] ); ?>

	<div class="ib-s-kostentabs__tabs" data-ib-tabs>
		<div class="ib-tabs__liste" role="tablist" aria-label="<?php echo esc_attr( $a['tag'] ); ?>" data-ib-reveal>
			<span class="ib-tabs__indikator" data-ib-tab-indikator aria-hidden="true"></span>
			<?php foreach ( $a['tabs'] as $i => $tab ) : ?>
				<button class="ib-tabs__tab" type="button" role="tab" id="<?php echo esc_attr( "{$id}-t{$i}" ); ?>" aria-controls="<?php echo esc_attr( "{$id}-p{$i}" ); ?>" aria-selected="<?php echo $i ? 'false' : 'true'; ?>"<?php echo $i ? ' tabindex="-1"' : ''; ?>>
					<span class="ib-s-kostentabs__lang"><?php echo esc_html( $tab['titel'] ); ?></span><span class="ib-s-kostentabs__kurz"><?php echo esc_html( $tab['kurz'] ?? $tab['titel'] ); ?></span>
				</button>
			<?php endforeach; ?>
		</div>

		<?php foreach ( $a['tabs'] as $i => $tab ) : ?>
			<div class="ib-s-kostentabs__panel" role="tabpanel" id="<?php echo esc_attr( "{$id}-p{$i}" ); ?>" aria-labelledby="<?php echo esc_attr( "{$id}-t{$i}" ); ?>"<?php echo $i ? ' hidden' : ''; ?>>
				<div class="ib-s-kostentabs__uebersicht" data-ib-stagger>
					<?php foreach ( $tab['teile'] ?? [] as $k => $t ) : ?>
						<?php if ( $k ) : ?><span class="ib-s-kostentabs__zeichen" data-ib-reveal="scale" aria-hidden="true">+</span><?php endif; ?>
						<div class="ib-karte ib-karte--kostenteil" data-ib-item>
							<span class="ib-tag"><?php echo esc_html( $t['label'] ?? '' ); ?></span>
							<?php $betrag( $t ); ?>
							<p class="ib-karte__text"><?php echo esc_html( $t['text'] ?? '' ); ?></p>
						</div>
					<?php endforeach; ?>
					<?php if ( ! empty( $tab['total'] ) ) : $t = $tab['total']; ?>
						<span class="ib-s-kostentabs__zeichen" data-ib-reveal="scale" aria-hidden="true">=</span>
						<div class="ib-karte ib-karte--kostenteil ib-s-kostentabs__total" data-ib-item>
							<span class="ib-tag ib-tag--invers"><?php echo esc_html( $t['label'] ?? '' ); ?></span>
							<?php $betrag( $t ); ?>
							<p class="ib-karte__text"><?php echo esc_html( $t['text'] ?? '' ); ?></p>
						</div>
					<?php endif; ?>
				</div>
				<?php if ( ! empty( $tab['hinweis'] ) ) : ?><p class="ib-s-kostentabs__hinweis" data-ib-item><?php echo wp_kses_post( $tab['hinweis'] ); ?></p><?php endif; ?>
			</div>
		<?php endforeach; ?>
	</div>
</section>
