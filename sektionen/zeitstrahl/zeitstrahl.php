<?php
/**
 * Sektion «Zeitstrahl» – Tagesablauf (Figma 278:10844 / 278:10972 / 294:10003)
 * Benötigt zeitstrahl.js (wp_enqueue_script nach ib-motion).
 *
 * get_template_part( 'template-parts/sektionen/zeitstrahl', null, [
 *   'id'      => 'tagesablauf',          // eindeutig pro Seite
 *   'flaeche' => 'creme-warm',
 *   'tag'     => 'Tagesablauf',
 *   'titel'   => 'Ein Tag, fünf Momente.',
 *   'text'    => 'Klicken Sie auf eine Tageszeit – oder blättern Sie mit den Pfeilen durch den Tag.',
 *   'aktiv'   => 1,                       // Index des zuerst offenen Stopps (0 = erster)
 *   'stopps'  => [
 *     [ 'name' => 'Vormittag', 'kurz' => 'Vorm.', 'thema' => 'Therapie & Bewegung',
 *       'bild' => 123, 'titel' => 'Bewegen, denken, kreativ sein.', 'text' => '…',
 *       'angebote' => [ 'Denk Spiel Spass', 'Gartenwerkstatt' ] ],
 *   ],
 *   'ende_label' => 'Nochmals von vorne', // Weiter-Label auf dem letzten Stopp
 * ] );
 */
$a = wp_parse_args( $args ?? [], [
	'id'         => 'zeitstrahl',
	'flaeche'    => 'creme-warm',
	'tag'        => '',
	'titel'      => '',
	'text'       => '',
	'aktiv'      => 0,
	'stopps'     => [],
	'ende_label' => 'Nochmals von vorne',
] );
$n     = count( $a['stopps'] );
$aktiv = max( 0, min( (int) $a['aktiv'], $n - 1 ) );
$id    = sanitize_html_class( $a['id'] );
$anteil = $n > 1 ? $aktiv / ( $n - 1 ) : 1;
?>
<section class="ib-sektion ib-s-zeit" data-flaeche="<?php echo esc_attr( $a['flaeche'] ); ?>">
	<?php get_template_part( 'template-parts/komponenten/sektionskopf', null, [ 'tag' => $a['tag'], 'titel' => $a['titel'], 'text' => $a['text'], 'zentriert' => true ] ); ?>

	<div class="ib-s-zeit__timeline" data-ib-tabs data-ib-zeitstrahl>
		<div class="ib-s-zeit__achse" role="tablist" aria-label="<?php echo esc_attr( $a['titel'] ); ?>" data-zeit-achse>
			<span class="ib-s-zeit__spur" data-zeit-spur aria-hidden="true"><span class="ib-s-zeit__linie" data-zeit-linie style="transform: scaleX(<?php echo esc_attr( $anteil ); ?>)"></span></span>
			<?php foreach ( $a['stopps'] as $i => $s ) :
				$zustand = $i < $aktiv ? 'vergangen' : ( $i === $aktiv ? 'aktiv' : 'zukunft' ); ?>
				<button class="ib-s-zeit__stopp" type="button" role="tab" id="<?php echo esc_attr( "{$id}-t{$i}" ); ?>" aria-controls="<?php echo esc_attr( "{$id}-p{$i}" ); ?>" aria-selected="<?php echo $i === $aktiv ? 'true' : 'false'; ?>" data-zustand="<?php echo esc_attr( $zustand ); ?>"<?php echo $i === $aktiv ? '' : ' tabindex="-1"'; ?>>
					<span class="ib-s-zeit__punkt-zeile" aria-hidden="true"><span class="ib-s-zeit__punkt-rahmen"><span class="ib-s-zeit__punkt"></span></span></span>
					<span class="ib-s-zeit__name"><span class="ib-s-zeit__name-lang"><?php echo esc_html( $s['name'] ); ?></span><span class="ib-s-zeit__name-kurz" aria-hidden="true"><?php echo esc_html( $s['kurz'] ?? $s['name'] ); ?></span></span>
					<?php if ( ! empty( $s['thema'] ) ) : ?><span class="ib-s-zeit__thema"><?php echo esc_html( $s['thema'] ); ?></span><?php endif; ?>
				</button>
			<?php endforeach; ?>
		</div>

		<div class="ib-s-zeit__karten" data-ib-reveal="scale">
		<?php foreach ( $a['stopps'] as $i => $s ) :
			$letzter = $i === $n - 1;
			$weiter  = $letzter ? $a['ende_label'] : 'Weiter: ' . $a['stopps'][ $i + 1 ]['name']; ?>
			<div class="ib-s-zeit__karte" role="tabpanel" id="<?php echo esc_attr( "{$id}-p{$i}" ); ?>" aria-labelledby="<?php echo esc_attr( "{$id}-t{$i}" ); ?>"<?php echo $i === $aktiv ? '' : ' hidden'; ?>>
				<div class="ib-bild ib-s-zeit__bild" data-ib-item>
					<?php echo wp_get_attachment_image( $s['bild'] ?? 0, 'large', false, [ 'loading' => 'lazy', 'alt' => '' ] ); ?>
				</div>
				<div class="ib-s-zeit__text">
					<div class="ib-s-zeit__kopfzeile" data-ib-item>
						<span class="ib-s-zeit__tageszeit ib-body-b"><?php echo esc_html( $s['name'] ); ?></span>
						<span class="ib-s-zeit__zaehler"><?php echo esc_html( sprintf( '%d von %d', $i + 1, $n ) ); ?></span>
					</div>
					<h3 class="ib-h2" data-ib-item><?php echo esc_html( $s['titel'] ?? '' ); ?></h3>
					<p class="ib-body" data-ib-item><?php echo wp_kses_post( $s['text'] ?? '' ); ?></p>
					<?php if ( ! empty( $s['angebote'] ) ) : ?>
						<ul class="ib-s-zeit__angebote" role="list" data-ib-item>
							<?php foreach ( $s['angebote'] as $angebot ) : ?><li class="ib-s-zeit__angebot"><?php echo esc_html( $angebot ); ?></li><?php endforeach; ?>
						</ul>
					<?php endif; ?>
					<div class="ib-s-zeit__nav" data-ib-item>
						<button class="ib-s-zeit__pfeil ib-s-zeit__pfeil--zurueck" type="button" data-zeit-zurueck aria-label="Zurück"<?php echo $i === 0 ? ' disabled' : ''; ?>><?php ib_icon( 'pfeil-links' ); ?></button>
						<button class="ib-s-zeit__pfeil ib-s-zeit__pfeil--weiter" type="button" data-zeit-weiter aria-label="<?php echo esc_attr( $weiter ); ?>"><?php ib_icon( 'pfeil-rechts' ); ?></button>
						<span class="ib-s-zeit__weiter-label" aria-hidden="true"><?php echo esc_html( $weiter ); ?></span>
					</div>
				</div>
			</div>
		<?php endforeach; ?>
		</div>
	</div>
</section>
