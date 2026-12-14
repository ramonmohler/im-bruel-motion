<?php
/**
 * Sektion «Preistabelle mit Text» (Figma 276:9964 / 276:10042 / 294:10193)
 * Zeilen = Komponente «Listenzeile», Typ Preis. Zeilen und Fusszeile sind in Figma
 * einzeln ein-/ausblendbar → hier einfach Einträge im Array weglassen / 'fuss' leer.
 *
 * get_template_part( 'template-parts/sektionen/preistabelle-text', null, [
 *   'flaeche' => 'creme',
 *   'tag'     => 'Weitere Kosten',
 *   'titel'   => 'Eintritt, Austritt und Pauschalen.',
 *   'text'    => 'Neben dem Tagestarif fallen einige Pauschalen an. …',
 *   'button'  => [ 'label' => 'Zimmer & Wohnen ansehen', 'url' => '/wohnen/' ],
 *   'spalten' => [ 'Position', 'CHF' ],
 *   'zeilen'  => [ [ 'titel' => 'Eintrittspauschale', 'beschreibung' => 'Administrativer Aufwand, einmalig', 'betrag' => '400.00' ] ],
 *   'fuss'    => 'Hotellerietarif pro Person und Tag, zuzüglich Betreuung und Pflege.',
 * ] );
 */
$a = wp_parse_args( $args ?? [], [
	'flaeche' => 'creme',
	'tag'     => '',
	'titel'   => '',
	'text'    => '',
	'button'  => [],
	'spalten' => [ 'Position', 'CHF' ],
	'zeilen'  => [],
	'fuss'    => '',
] );
?>
<section class="ib-sektion ib-s-preise" data-flaeche="<?php echo esc_attr( $a['flaeche'] ); ?>">
	<div class="ib-s-preise__inhalt">
		<div class="ib-s-preise__text" data-ib-stagger>
			<?php if ( $a['tag'] ) : ?><span class="ib-tag" data-ib-item><?php echo esc_html( $a['tag'] ); ?></span><?php endif; ?>
			<h2 class="ib-h2" data-ib-split><?php echo esc_html( $a['titel'] ); ?></h2>
			<?php if ( $a['text'] ) : ?><p class="ib-body" data-ib-item><?php echo wp_kses_post( $a['text'] ); ?></p><?php endif; ?>
			<?php if ( ! empty( $a['button']['label'] ) ) : ?>
				<div data-ib-item><?php get_template_part( 'template-parts/komponenten/button', null, [ 'label' => $a['button']['label'], 'url' => $a['button']['url'] ?? '#' ] ); ?></div>
			<?php endif; ?>
		</div>

		<div class="ib-s-preise__tabelle" data-ib-reveal="rechts">
			<div class="ib-s-preise__kopfzeile" aria-hidden="true"><span><?php echo esc_html( $a['spalten'][0] ); ?></span><span><?php echo esc_html( $a['spalten'][1] ); ?></span></div>
			<ul class="ib-listenzeilen" role="list" data-ib-stagger aria-label="<?php echo esc_attr( $a['titel'] . ' (' . $a['spalten'][1] . ')' ); ?>">
				<?php foreach ( $a['zeilen'] as $z ) {
					get_template_part( 'template-parts/komponenten/listenzeile', null, [ 'typ' => 'preis', 'titel' => $z['titel'], 'beschreibung' => $z['beschreibung'] ?? '', 'betrag' => $z['betrag'] ] );
				} ?>
			</ul>
			<?php if ( $a['fuss'] ) : ?><p class="ib-s-preise__fuss"><?php echo esc_html( $a['fuss'] ); ?></p><?php endif; ?>
		</div>
	</div>
</section>
