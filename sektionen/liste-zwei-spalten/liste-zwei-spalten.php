<?php
/**
 * Sektion «Liste – zwei Spalten» (Figma 283:10344 / 283:10345 / 294:9734)
 * Typ «Einfach»: 'tabs' leer lassen, Zeilen in 'spalte1' und 'spalte2'.
 * Typ «Mit Tabs»: 'tabs' = Filter für Spalte 1 (jeder Tab mit eigenen Zeilen).
 * Zeile: [ 'typ' => 'link'|'download', 'titel' => …, 'beschreibung' => …, 'url' => … ]
 *        (Download: 'url' = wp_get_attachment_url( $id ), Dateityp-Tag automatisch)
 *
 * get_template_part( 'template-parts/sektionen/liste-zwei-spalten', null, [
 *   'id'      => 'stellen',
 *   'flaeche' => 'creme',                     // Mit Tabs: creme · Einfach: creme-warm
 *   'tag'     => 'Offene Stellen',
 *   'titel'   => 'Finden Sie Ihre Stelle.',
 *   'tabs'    => [ [ 'titel' => 'Alle Stellen', 'kurz' => 'Alle', 'zeilen' => [ … ] ], … ],
 *   'spalte1' => [],                          // nur ohne Tabs
 *   'spalte2' => [ … ],
 *   'zeilen_flaeche' => 'abgesetzt',          // Spalte 1: seite | abgesetzt
 *   'button'  => [ 'label' => 'Alle offenen Stellen', 'url' => '/stellen/' ],
 *   'person'  => [ 'bild' => 123, 'name' => 'Maja Schröder', 'funktion' => 'Ansprechperson Bewerbungen', 'telefon' => '061 756 33 44' ],
 * ] );
 */
$a = wp_parse_args( $args ?? [], [
	'id'             => 'liste',
	'flaeche'        => 'creme',
	'tag'            => '',
	'titel'          => '',
	'tabs'           => [],
	'spalte1'        => [],
	'spalte2'        => [],
	'zeilen_flaeche' => 'seite',
	'button'         => [],
	'person'         => [],
] );
$id     = sanitize_html_class( $a['id'] );
$mit_tabs = ! empty( $a['tabs'] );

$liste = function ( $zeilen, $flaeche = 'seite' ) {
	echo '<ul class="ib-listenzeilen" role="list" data-ib-stagger>';
	foreach ( $zeilen as $z ) {
		get_template_part( 'template-parts/komponenten/listenzeile', null, [
			'typ'          => $z['typ'] ?? 'download',
			'titel'        => $z['titel'] ?? '',
			'beschreibung' => $z['beschreibung'] ?? '',
			'url'          => $z['url'] ?? '#',
			'flaeche'      => $flaeche,
		] );
	}
	echo '</ul>';
};
?>
<section class="ib-sektion ib-s-liste2<?php echo $mit_tabs ? '' : ' ib-s-liste2--einfach'; ?>" data-flaeche="<?php echo esc_attr( $a['flaeche'] ); ?>">
	<?php get_template_part( 'template-parts/komponenten/sektionskopf', null, [ 'tag' => $a['tag'], 'titel' => $a['titel'], 'zentriert' => true ] ); ?>

	<div class="ib-s-liste2__bereich"<?php echo $mit_tabs ? ' data-ib-tabs' : ''; ?>>
		<?php if ( $mit_tabs ) : ?>
			<div class="ib-tabs__liste" role="tablist" aria-label="<?php echo esc_attr( $a['tag'] ); ?>" data-ib-reveal>
				<span class="ib-tabs__indikator" data-ib-tab-indikator aria-hidden="true"></span>
				<?php foreach ( $a['tabs'] as $i => $tab ) : ?>
					<button class="ib-tabs__tab" type="button" role="tab" id="<?php echo esc_attr( "{$id}-t{$i}" ); ?>" aria-controls="<?php echo esc_attr( "{$id}-p{$i}" ); ?>" aria-selected="<?php echo $i ? 'false' : 'true'; ?>"<?php echo $i ? ' tabindex="-1"' : ''; ?>>
						<span class="ib-s-liste2__lang"><?php echo esc_html( $tab['titel'] ); ?></span><span class="ib-s-liste2__kurz"><?php echo esc_html( $tab['kurz'] ?? $tab['titel'] ); ?></span>
					</button>
				<?php endforeach; ?>
			</div>
		<?php endif; ?>

		<div class="ib-s-liste2__inhalt">
			<div class="ib-s-liste2__spalte">
				<?php if ( $mit_tabs ) :
					foreach ( $a['tabs'] as $i => $tab ) : ?>
						<div role="tabpanel" id="<?php echo esc_attr( "{$id}-p{$i}" ); ?>" aria-labelledby="<?php echo esc_attr( "{$id}-t{$i}" ); ?>"<?php echo $i ? ' hidden' : ''; ?>>
							<?php $liste( $tab['zeilen'] ?? [], $a['zeilen_flaeche'] ); ?>
						</div>
					<?php endforeach;
				else :
					$liste( $a['spalte1'], $a['zeilen_flaeche'] );
				endif; ?>
				<?php if ( ! empty( $a['button']['label'] ) ) : ?>
					<div class="ib-s-liste2__button" data-ib-reveal><?php get_template_part( 'template-parts/komponenten/button', null, [ 'label' => $a['button']['label'], 'url' => $a['button']['url'] ?? '#' ] ); ?></div>
				<?php endif; ?>
			</div>

			<?php if ( $a['spalte2'] ) : ?>
				<div class="ib-s-liste2__spalte"><?php $liste( $a['spalte2'] ); ?></div>
			<?php endif; ?>

			<?php if ( ! empty( $a['person']['name'] ) ) : $p = $a['person']; ?>
				<article class="ib-karte ib-karte--person ib-s-liste2__person" data-ib-reveal="rechts">
					<div class="ib-bild"><?php echo wp_get_attachment_image( $p['bild'] ?? 0, 'medium_large', false, [ 'loading' => 'lazy', 'alt' => '', 'data-ib-parallax' => '' ] ); ?></div>
					<div class="ib-karte__text-gruppe">
						<h3 class="ib-karte__name"><?php echo esc_html( $p['name'] ); ?></h3>
						<?php if ( ! empty( $p['funktion'] ) ) : ?><p class="ib-karte__funktion"><?php echo esc_html( $p['funktion'] ); ?></p><?php endif; ?>
						<?php if ( ! empty( $p['telefon'] ) ) : ?><p class="ib-karte__zusatz"><a href="<?php echo esc_url( 'tel:' . preg_replace( '/[^0-9+]/', '', $p['telefon'] ) ); ?>"><?php echo esc_html( $p['telefon'] ); ?></a></p><?php endif; ?>
					</div>
				</article>
			<?php endif; ?>
		</div>
	</div>
</section>
