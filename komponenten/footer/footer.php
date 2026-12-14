<?php
/** Footer – Inhalte über den Customizer oder ACF-Optionsseite pflegen. */
?>
<footer class="ib-footer">
  <a class="ib-footer__logo" href="<?php echo esc_url( home_url( '/' ) ); ?>" aria-label="Startseite" data-ib-reveal="fade">
    <img src="<?php echo esc_url( get_theme_file_uri( 'assets/img/logo-hell.svg' ) ); ?>" alt="">
  </a>
  <div class="ib-footer__inhalt">
    <p class="ib-lead" data-ib-reveal>Ein Zuhause seit Generationen.</p>
    <div class="ib-footer__spalten" data-ib-stagger>
      <div class="ib-footer__spalte" data-ib-item><h2 class="ib-overline">Adresse</h2><p>Alterszentrum «Im Brüel»<br>Pfeffingerstrasse 10<br>4147 Aesch</p></div>
      <div class="ib-footer__spalte" data-ib-item><h2 class="ib-overline">Sekretariat</h2><p>Mo–Mi 08.30–12.00, 14.00–16.30<br>Do 08.30–12.00<br>Fr 08.30–12.00, 14.00–16.00</p></div>
      <div class="ib-footer__spalte" data-ib-item><h2 class="ib-overline">Kontakt</h2><p><a href="tel:+41617563344">061 756 33 44</a><br><?php echo antispambot( '<a href="mailto:sekretariat@az-imbruel.ch">sekretariat@az-imbruel.ch</a>' ); ?></p></div>
    </div>
  </div>
</footer>
