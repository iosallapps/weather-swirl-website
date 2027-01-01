"""Confidențialitate și termeni în română. Același conținut ca legal_en.py."""

PRIVACY = """
<h2>Pe scurt</h2>
<p>Weather Swirl nu are cont. Localitățile, unitățile și alertele tale sunt păstrate pe iPhone.</p>
<p>Ca să îți arate vremea, aplicația trebuie să întrebe servicii meteo și de hărți despre un loc. Google Firebase numără cum e folosită aplicația și unde dă erori: în Europa doar după ce spui da, în rest până oprești tu. Fără abonament, aplicația arată reclame de la Google. RevenueCat și Apple se ocupă de achiziții. Pagina aceasta spune ce primește fiecare.</p>
<h2>Cine răspunde</h2>
<p>Weather Swirl este făcută și publicată de <strong>{dev}</strong> („noi”), care răspunde de datele personale descrise aici. Scrie la <a href="mailto:{mail}">{mail}</a>.</p>
<h2>Locația ta</h2>
<p>Aplicația îți cere locația ca să îți arate vremea, furtunile și alertele pentru locul în care ești. Poți refuza și poți căuta o localitate.</p>
<ul>
<li><strong>Apple Weather</strong> primește o poziție rotunjită sau localitatea aleasă de tine și răspunde cu prognoza și alertele oficiale. La fel se întâmplă când aplicația se actualizează în fundal pentru alerte și widgeturi.</li>
<li><strong>Apple Maps</strong> desenează harta. Apple primește bucata de hartă la care te uiți. În introducere, harta merge exact unde ești, iar Apple primește acolo și poziția ta exactă, ca să spună numele străzii.</li>
<li><strong>Căutarea localităților și numele locurilor</strong> vin tot de la Apple, deci Apple primește ce scrii în căutare și locul al cărui nume e necesar.</li>
</ul>
<p>Aplicația nu salvează poziția ta exactă. Aplicația nu ne trimite niciodată poziția ta. Despre loc putem vedea doar țara sau orașul estimat de Google, descris mai jos, la Firebase și la reclame.</p>
<h2>Hărțile meteo</h2>
<p>Straturile hărții și datele despre furtuni sunt luate direct de la servicii meteo publice:</p>
<ul>
<li>Deutscher Wetterdienst, Germania (maps.dwd.de)</li>
<li>NOAA, Statele Unite (nowcoast.noaa.gov și mapservices.weather.noaa.gov)</li>
<li>National Hurricane Center, Statele Unite (www.nhc.noaa.gov)</li>
</ul>
<p>Ca orice server de pe internet, ele văd adresa ta IP și ce s-a cerut, de exemplu bucata de hartă. Aplicația nu le trimite niciun nume și niciun identificator.</p>
<h2>Ce rămâne pe iPhone</h2>
<p>Localitățile, unitățile, alertele alese, ultima prognoză și textele widgeturilor sunt păstrate pe iPhone. Tot acolo sunt calculate sfaturile și alertele. Dacă ștergi aplicația, dispar de pe telefon. Pot rămâne în copiile de siguranță făcute de tine.</p>
<h2>Cum numărăm folosirea aplicației (Google Firebase Analytics)</h2>
<p>Ca să vedem ce merge și ce nu, aplicația poate număra ce ecrane și ce pași sunt folosiți, dacă locația, notificările și urmărirea au fost permise și când sunt arătate, cumpărate sau refuzate abonamentele și la ce preț. Mai notează dacă folosești versiunea gratuită, o perioadă de probă, un abonament sau dacă ai avut unul. Nu conține niciodată numele, localitățile sau poziția ta, nici ceva scris de tine.</p>
<p>Firebase adaugă un identificator la întâmplare pentru această copie a aplicației, modelul de iPhone, versiunea de iOS și a aplicației, limba și o țară sau un oraș estimate de Google din adresa IP.</p>
<h2>Cum arată prima pagină cu abonamente (Google Firebase Remote Config)</h2>
<p>Când numărarea e pornită, aplicația întreabă Firebase și cum să arate pagina cu abonamente de la sfârșitul introducerii: cum sunt prezentate abonamentele, care e ales la început și dacă pagina poate fi închisă fără să alegi ceva. Prețurile nu se schimbă de aici.</p>
<p>Odată cu întrebarea, Firebase primește un identificator pentru această copie a aplicației, versiunea aplicației și de iOS, limba, țara și fusul orar setate pe iPhone, când ai deschis prima dată aplicația și dacă folosești versiunea gratuită, o perioadă de probă sau un abonament. Când numărarea e oprită, aplicația nu întreabă și folosește setările cu care a venit.</p>
<h2>Rapoartele de erori (Google Firebase Crashlytics)</h2>
<p>Dacă aplicația dă o eroare, Crashlytics primește detaliile tehnice ale erorii, modelul de iPhone, versiunea de iOS și a aplicației și un identificator pentru această copie a aplicației. Le folosim doar ca să găsim și să reparăm defecte.</p>
<h2>Reclamele (Google AdMob)</h2>
<p>Fără abonament, aplicația arată uneori o reclamă de la Google pe tot ecranul: după introducere și când deschizi aplicația, cel mult una la 5 minute. Orice abonament scoate reclamele, la fel și plata pe viață.</p>
<ul>
<li><strong>Ce nu îi dă aplicația lui Google pentru reclame:</strong> numele, localitățile sau poziția ta exactă.</li>
<li><strong>Ce primește singur programul de reclame al Google:</strong> adresa ta IP, din care poate estima cam unde ești, detalii despre iPhone și aplicație, ce reclame vezi sau atingi și rapoarte tehnice despre cum merg reclamele.</li>
<li><strong>Identificatorul de publicitate</strong> al iPhone-ului ajunge la Google doar dacă permiți urmărirea când apare întrebarea de la Apple. Dacă refuzi, reclamele apar în continuare, dar fără acest identificator.</li>
</ul>
<p>În Spațiul Economic European, Regatul Unit și Elveția, formularul de consimțământ al Google apare înainte de orice reclamă, iar răspunsul tău hotărăște dacă reclamele pot fi personalizate. Ca să știe dacă formularul e necesar, aplicația întreabă Google când o deschizi. În restul lumii reclamele pot fi personalizate. Google explică <a href="https://policies.google.com/technologies/partner-sites?hl=ro">cum folosește datele din aplicațiile care îi arată reclamele</a>.</p>
<p>Te poți răzgândi oricând: acolo unde se aplică, formularul e în aplicație, la Setări, <strong>Opțiuni de confidențialitate</strong>. Urmărirea o schimbi din Configurări pe iPhone, la Intimitate și securitate, apoi Urmărire.</p>
<h2>Alegerea ta despre numărare, rapoarte și pagina cu abonamente</h2>
<ul>
<li><strong>În Spațiul Economic European, Regatul Unit și Elveția</strong> hotărăște răspunsul tău din formularul de consimțământ al Google. Nimic nu ajunge la Firebase înainte să spui da.</li>
<li><strong>În restul lumii</strong> toate trei sunt pornite de la început.</li>
<li><strong>Oriunde ai fi</strong>, poți schimba oricând alegerea din aplicație, la Setări, cu butonul <strong>Ajută la îmbunătățirea aplicației</strong>. Un singur buton le acoperă pe toate trei.</li>
</ul>
<h2>Achizițiile (Apple și RevenueCat)</h2>
<p>Plata o încasează Apple. Noi nu vedem numele, adresa de email sau cardul tău. RevenueCat îi spune aplicației dacă ai un abonament activ. Primește istoricul achizițiilor din această aplicație, un identificator la întâmplare, modelul de iPhone, versiunea de iOS și a aplicației, limba și țara din App Store. Când numărarea e pornită, primește și identificatorul de la Firebase, ca reînnoirile și rambursările, care au loc în afara aplicației, să apară în aceleași cifre.</p>
<h2>Temeiuri legale (SEE, Regatul Unit și Elveția)</h2>
<ul>
<li><strong>Consimțământul</strong> pentru locație, pentru numărare, pentru rapoartele de erori, pentru setările paginii cu abonamente și pentru reclame. Îl poți retrage oricând, fără efect asupra a ceea ce s-a făcut înainte.</li>
<li><strong>Contractul</strong> pentru vremea pe care o ceri și pentru achiziții.</li>
<li><strong>Interesul legitim</strong> pentru a răspunde la emailurile tale.</li>
</ul>
<h2>Cine primește date</h2>
<ul>
<li>Apple: <a href="https://www.apple.com/legal/privacy/">politica de confidențialitate</a></li>
<li>Google Firebase: <a href="https://firebase.google.com/support/privacy">informații despre confidențialitate</a> și <a href="https://policies.google.com/privacy?hl=ro">politica de confidențialitate</a></li>
<li>Google AdMob: <a href="https://policies.google.com/technologies/partner-sites?hl=ro">cum folosește Google aceste date</a></li>
<li>RevenueCat: <a href="https://www.revenuecat.com/privacy">politica de confidențialitate</a></li>
<li>Deutscher Wetterdienst: <a href="https://www.dwd.de">dwd.de</a></li>
<li>NOAA și National Hurricane Center: <a href="https://www.noaa.gov">noaa.gov</a></li>
</ul>
<p>Unele lucrează în Statele Unite și în alte țări. Când Google și RevenueCat prelucrează pentru noi date din SEE, Regatul Unit sau Elveția, o fac cu garanțiile cerute de lege, cum sunt clauzele contractuale standard ale Comisiei Europene.</p>
<h2>Cât timp se păstrează</h2>
<ul>
<li>Pe iPhone: până ștergi datele sau aplicația.</li>
<li>Firebase Analytics: 14 luni.</li>
<li>Rapoartele de erori: 90 de zile.</li>
<li>Datele despre reclame: hotărăște Google, după <a href="https://policies.google.com/technologies/retention?hl=ro">regulile lui de păstrare</a>.</li>
<li>RevenueCat: cât e nevoie pentru achiziția ta și pentru regulile contabile.</li>
<li>Emailurile către noi: cât e nevoie ca să îți răspundem.</li>
</ul>
<h2>Acest site</h2>
<p>weatherswirl.com nu folosește cookie-uri, nu numără vizitatorii și nu încarcă nimic de la alte companii. Este găzduit pe GitHub Pages, iar GitHub poate păstra adresele IP ale vizitatorilor din motive de securitate: <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement">declarația GitHub</a>.</p>
<h2>Copiii</h2>
<p>Aplicația nu se adresează copiilor sub 13 ani sau sub 16 ani, unde legea cere această vârstă, și nu colectăm cu bună știință datele lor.</p>
<h2>Drepturile tale</h2>
<p>În funcție de țara în care locuiești, poți întreba ce date există despre tine, poți primi o copie, poți cere corectarea sau ștergerea lor, poți limita sau refuza folosirea lor și îți poți retrage consimțământul. Folosirea acestor drepturi nu te costă nimic.</p>
<p>În unele locuri, cum sunt anumite state din SUA, transmiterea datelor către Google pentru reclame personalizate poate fi considerată vânzare sau partajare. O poți refuza: spui nu la urmărire sau ne scrii.</p>
<p>Nu există cont, deci nu te putem găsi după nume în Firebase sau RevenueCat. Scrie la <a href="mailto:{mail}">{mail}</a>, îți spunem ce se poate găsi și te ajutăm. În SEE și Regatul Unit poți depune și o plângere la autoritatea pentru protecția datelor.</p>
<h2>Modificări</h2>
<p>Dacă politica se schimbă, se schimbă și data de sus, iar orice folosire nouă a datelor va fi descrisă aici.</p>
"""

TERMS = """
<h2>Între tine și noi</h2>
<p>Acești termeni sunt o înțelegere între tine și <strong>{dev}</strong>, care face Weather Swirl („aplicația”). Dacă folosești aplicația, îi accepți. Apple nu este parte în ei și nu răspunde de aplicație.</p>
<h2>Vremea poate ieși altfel</h2>
<p><strong>Weather Swirl nu înlocuiește avertizările oficiale.</strong> Prognozele, hărțile, traseele furtunilor, sfaturile și alertele pot fi greșite, întârziate, incomplete sau pot lipsi. Nu te baza doar pe aplicație când e vorba de viață, sănătate sau bunuri.</p>
<ul>
<li>În caz de pericol, urmează avertizările și indicațiile serviciului meteo și ale autorităților locale.</li>
<li>Aplicația arată furtunile tropicale, dar nu trimite alerte de furtună.</li>
<li>Alertele ei sunt calculate pe iPhone, din ultima prognoză pe care o are. Pot veni târziu sau deloc, de exemplu fără internet, cu notificările oprite sau când iOS nu lasă aplicația să se actualizeze.</li>
<li>Sfaturile despre îngheț, vânt, ploaie și activități sunt generale. Tu hotărăști dacă e sigur să zbori cu drona, să ieși pe apă sau să lucrezi la înălțime, după regulile din locul în care ești.</li>
<li>Radar în direct există doar pentru Statele Unite și Germania. Alertele oficiale nu există în toate țările.</li>
</ul>
<h2>De unde vin datele</h2>
<p>Prognoza și alertele oficiale vin de la Apple Weather, iar Apple publică lista <a href="https://weatherkit.apple.com/legal-attribution.html">surselor de date</a>. Datele despre furtuni vin de la National Hurricane Center. Datele hărții vin de la Deutscher Wetterdienst, cu licența <a href="https://creativecommons.org/licenses/by/4.0/deed.ro">CC BY 4.0</a>, și de la NOAA. Aplicația redesenează și colorează aceste date, deci ce vezi nu este material oficial.</p>
<p>Weather Swirl nu este făcută și nici aprobată de NOAA, National Weather Service, National Hurricane Center, Deutscher Wetterdienst sau Apple.</p>
<h2>Ce poți face</h2>
<p>Poți folosi aplicația pentru tine, pe dispozitive Apple care îți aparțin sau pe care le controlezi, după acești termeni și după <a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/">acordul standard de licență</a> al Apple. Unde diferă, se aplică acești termeni, în limitele legii. Nu copia, nu revinde și nu desface aplicația, nu ocoli abonamentele și nu extrage automat date din ea.</p>
<h2>Folosire gratuită și abonamente</h2>
<p>Aplicația poate fi folosită fără să plătești, iar atunci arată reclame. Un abonament scoate reclamele și adaugă mai multe localități și alerte, sfaturi pentru toată săptămâna, mai multe activități, harta până la 5 zile înainte, limitele tale și mai multe widgeturi. Aplicația îți arată ce este inclus și prețul înainte să cumperi.</p>
<ul>
<li><strong>Abonamentele săptămânale, lunare și anuale</strong> se reînnoiesc singure până le anulezi. Contul tău Apple este taxat în ultimele 24 de ore dinaintea fiecărei perioade noi.</li>
<li><strong>Pe viață</strong> înseamnă o singură plată, nu un abonament. Păstrează deschise aceleași funcții cât timp aplicația este oferită.</li>
<li><strong>Perioada gratuită.</strong> Unde App Store îți oferă una, vezi cât ține înainte să începi. La sfârșitul ei începe abonamentul și plătești, dacă nu anulezi cu cel puțin 24 de ore înainte.</li>
<li><strong>Anulezi</strong> din Configurări pe iPhone: apasă pe numele tău, apoi Abonamente. Abonamentul rămâne deschis până la sfârșitul perioadei plătite.</li>
<li><strong>Rambursările</strong> le hotărăște Apple, la <a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a>.</li>
<li><strong>iPhone nou.</strong> Deschide abonamentele în aplicație și apasă Restaurează, conectat cu același cont Apple.</li>
</ul>
<h2>Fără garanții</h2>
<p>Aplicația depinde de servicii pe care nu le controlăm. Ele se pot schimba, pot încetini sau se pot opri. În limitele legii, aplicația este oferită așa cum este, fără promisiunea că nu are defecte sau că e mereu disponibilă.</p>
<h2>Răspundere</h2>
<p>În limitele legii, nu răspundem pentru pierderi indirecte și nici pentru pierderi din hotărâri luate pe baza unei prognoze, a unei hărți, a unui sfat sau a unei alerte din aplicație ori a uneia care nu a venit. Unde răspunderea nu poate fi exclusă, ea se limitează la suma plătită de tine pentru aplicație în ultimele douăsprezece luni. Nimic de aici nu limitează răspunderea pe care legea nu permite să o limităm, cum ar fi pentru deces, vătămare sau fraudă.</p>
<h2>Drepturile tale de consumator</h2>
<p>Acești termeni nu îți iau niciun drept pe care legea din țara ta ți-l dă în calitate de consumator.</p>
<h2>Modificări și legea aplicabilă</h2>
<p>Putem schimba aplicația și acești termeni. Data de sus se schimbă odată cu ei. O schimbare nu se aplică niciodată unei perioade deja plătite. Se aplică legea țării în care se află dezvoltatorul, fără să îți fie atinse drepturile de consumator.</p>
<h2>Contact</h2>
<p><a href="mailto:{mail}">{mail}</a></p>
"""
