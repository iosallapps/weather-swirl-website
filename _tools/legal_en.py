"""Privacy and terms in English. Each fact was read in the app's code."""

PRIVACY = """
<h2>In short</h2>
<p>Weather Swirl has no account. Your towns, units and alerts are kept on your iPhone.</p>
<p>To show you the weather, the app has to ask weather and map services about a place. Google Firebase counts how the app is used and where it fails: in Europe only after you say yes, elsewhere until you turn it off. Without a plan, the app shows ads from Google. RevenueCat and Apple handle purchases. This page says what each of them receives.</p>
<h2>Who is responsible</h2>
<p>Weather Swirl is made and published by <strong>{dev}</strong> ("we"), who is responsible for the personal data described here. Write to <a href="mailto:{mail}">{mail}</a>.</p>
<h2>Your location</h2>
<p>The app asks for your location to show the weather, storms and alerts for the place you are in. You can say no and search for a town instead.</p>
<ul>
<li><strong>Apple Weather</strong> receives a rounded position, or the town you chose, to answer with the forecast and the official alerts. This also happens when the app refreshes in the background for your alerts and widgets.</li>
<li><strong>Apple Maps</strong> draws the map. Apple receives the piece of map you look at. In the introduction the map moves to exactly where you are, and Apple also receives your exact position there to tell the name of the street.</li>
<li><strong>Town search and place names</strong> are answered by Apple too, so Apple receives what you type in the search and the place whose name is needed.</li>
</ul>
<p>The app does not save your exact position. The app never sends us your position. The only thing we can see about place is the country or city that Google estimates, described under Firebase and ads below.</p>
<h2>Weather maps</h2>
<p>The layers on the map and the storm data are loaded straight from public weather services:</p>
<ul>
<li>Deutscher Wetterdienst, Germany (maps.dwd.de)</li>
<li>NOAA, United States (nowcoast.noaa.gov and mapservices.weather.noaa.gov)</li>
<li>National Hurricane Center, United States (www.nhc.noaa.gov)</li>
</ul>
<p>Like any server on the internet, they see your IP address and what was asked for, such as the piece of map. The app sends them no name and no identifier.</p>
<h2>Kept on your iPhone</h2>
<p>Your towns, units, alert choices, the last forecast and the widget texts are stored on your iPhone. The advice and the alerts are worked out there. Delete the app and they are gone from it. Your own iPhone backups may still contain them.</p>
<h2>Counting how the app is used (Google Firebase Analytics)</h2>
<p>To see what works and what does not, the app can count which screens and steps are used, whether location, notifications and tracking were allowed, and when plans are shown, bought or not bought, and at what price. It also notes whether you are on the free version, a trial, a plan, or had one before. It never contains your name, your towns, your position or anything you type.</p>
<p>Firebase adds a random identifier for this copy of the app, your iPhone model, iOS and app version, language, and a country or city that Google estimates from your IP address.</p>
<h2>How the first plans page looks (Google Firebase Remote Config)</h2>
<p>When counting is on, the app also asks Firebase how the plans page at the end of the introduction should look: how the plans are shown, which one is selected first, and whether the page can be closed without choosing. It does not change prices.</p>
<p>With the question, Firebase receives an identifier for this copy of the app, the app and iOS version, your language, country and time zone as set on your iPhone, when you first opened the app, and whether you are on the free version, a trial or a plan. When counting is off, the app does not ask and uses the settings it came with.</p>
<h2>Crash reports (Google Firebase Crashlytics)</h2>
<p>If the app fails, Crashlytics receives the technical details of the failure, your iPhone model, iOS and app version, and an identifier for this copy of the app. We use them only to find and fix faults.</p>
<h2>Ads (Google AdMob)</h2>
<p>Without a plan, the app sometimes shows a full-screen ad from Google: after the introduction, and when you open the app, at most one every 5 minutes. Any plan removes the ads, and so does the lifetime purchase.</p>
<ul>
<li><strong>What the app does not give Google for ads:</strong> your name, your towns or your exact position.</li>
<li><strong>What Google’s ad software receives by itself:</strong> your IP address, from which it can estimate roughly where you are, details about your iPhone and the app, which ads you see or tap, and technical reports about how the ads work.</li>
<li><strong>The advertising identifier</strong> of your iPhone reaches Google only if you allow tracking when Apple’s question appears. If you say no, ads still come, but without that identifier.</li>
</ul>
<p>In the European Economic Area, the United Kingdom and Switzerland, Google’s consent form comes before any ad, and your answer decides whether ads may be personalized. To know whether the form is needed, the app asks Google when it opens. Elsewhere ads may be personalized. Google explains <a href="https://policies.google.com/technologies/partner-sites">how it uses data from apps that show its ads</a>.</p>
<p>You can change your mind at any time: the form is in the app under Settings, <strong>Privacy choices</strong>, where it applies. Tracking is in the iPhone’s Settings app, under Privacy &amp; Security, then Tracking.</p>
<h2>Your choice about counting, crash reports and the plans page</h2>
<ul>
<li><strong>In the European Economic Area, the United Kingdom and Switzerland</strong> your answer in Google’s consent form decides. Nothing is sent to Firebase before you say yes.</li>
<li><strong>Elsewhere</strong> all three are on from the start.</li>
<li><strong>Everywhere</strong> you can change it at any time in the app, under Settings, with the switch <strong>Help make the app better</strong>. One switch covers all three.</li>
</ul>
<h2>Purchases (Apple and RevenueCat)</h2>
<p>Apple takes the payment. We do not see your name, email address or card. RevenueCat tells the app whether a plan is active. It receives your purchase history in this app, a random identifier, your iPhone model, iOS and app version, language and App Store country. When counting is on, it also receives the random Firebase identifier, so renewals and refunds, which happen outside the app, appear in the same counts.</p>
<h2>Legal bases (EEA, United Kingdom and Switzerland)</h2>
<ul>
<li><strong>Consent</strong> for your location, for counting, for crash reports, for the settings of the plans page and for ads. You can take it back at any time, without affecting what happened before.</li>
<li><strong>Contract</strong> for showing you the weather you ask for and for handling purchases.</li>
<li><strong>Legitimate interest</strong> for answering your emails.</li>
</ul>
<h2>Who receives data</h2>
<ul>
<li>Apple: <a href="https://www.apple.com/legal/privacy/">privacy policy</a></li>
<li>Google Firebase: <a href="https://firebase.google.com/support/privacy">privacy information</a> and <a href="https://policies.google.com/privacy">privacy policy</a></li>
<li>Google AdMob: <a href="https://policies.google.com/technologies/partner-sites">how Google uses this data</a></li>
<li>RevenueCat: <a href="https://www.revenuecat.com/privacy">privacy policy</a></li>
<li>Deutscher Wetterdienst: <a href="https://www.dwd.de">dwd.de</a></li>
<li>NOAA and the National Hurricane Center: <a href="https://www.noaa.gov">noaa.gov</a></li>
</ul>
<p>Some of them work in the United States and other countries. Where Google and RevenueCat handle data from the EEA, the United Kingdom or Switzerland for us, they do so under the safeguards the law asks for, such as the European Commission’s standard contractual clauses.</p>
<h2>How long it is kept</h2>
<ul>
<li>On your iPhone: until you delete it or the app.</li>
<li>Firebase Analytics: 14 months.</li>
<li>Crash reports: 90 days.</li>
<li>Ad data: Google decides, as described in its <a href="https://policies.google.com/technologies/retention">retention rules</a>.</li>
<li>RevenueCat: as long as needed for your purchase and for accounting rules.</li>
<li>Emails to us: as long as needed to answer you.</li>
</ul>
<h2>This website</h2>
<p>weatherswirl.com sets no cookies, counts no visitors and loads nothing from other companies. It is hosted on GitHub Pages, and GitHub may keep the IP addresses of visitors for security: <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement">GitHub privacy statement</a>.</p>
<h2>Children</h2>
<p>The app is not aimed at children under 13, or under 16 where the law sets that age, and we do not knowingly collect their data.</p>
<h2>Your rights</h2>
<p>Depending on where you live, you can ask what data is held about you, get a copy, have it corrected or deleted, limit or object to its use, and take back your consent. Using these rights costs you nothing.</p>
<p>In some places, such as certain states of the USA, passing data to Google for personalized ads can count as selling or sharing it. You can refuse it: say no to tracking, or write to us.</p>
<p>There is no account, so we cannot find you by name in Firebase or RevenueCat. Write to <a href="mailto:{mail}">{mail}</a> and we will tell you what can be found and help you. In the EEA and the United Kingdom you can also complain to your data protection authority.</p>
<h2>Changes</h2>
<p>If this policy changes, the date at the top changes too, and new uses of data are described here.</p>
"""

TERMS = """
<h2>Between you and us</h2>
<p>These terms are an agreement between you and <strong>{dev}</strong>, who makes Weather Swirl ("the app"). By using the app you accept them. Apple is not a party to them and is not responsible for the app.</p>
<h2>Weather can turn out differently</h2>
<p><strong>Weather Swirl does not replace official warnings.</strong> Forecasts, maps, storm tracks, advice and alerts can be wrong, late, incomplete or missing. Do not rely on the app alone where life, health or property is at stake.</p>
<ul>
<li>In danger, follow the warnings and instructions of your weather service and local authorities.</li>
<li>The app shows tropical storms but does not send storm alerts.</li>
<li>Its own alerts are worked out on your iPhone from the last forecast it has. They may come late or not at all, for example without internet, with notifications off, or when iOS does not let the app refresh.</li>
<li>Advice about frost, wind, rain and activities is general. Whether it is safe to fly a drone, go on the water or work at height is your decision, with the rules that apply where you are.</li>
<li>Live radar exists only for the United States and Germany. Official alerts are not available in every country.</li>
</ul>
<h2>Where the data comes from</h2>
<p>The forecast and the official alerts come from Apple Weather, whose <a href="https://weatherkit.apple.com/legal-attribution.html">data sources</a> Apple lists. Storm data comes from the National Hurricane Center. Map data comes from Deutscher Wetterdienst, under the <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a> license, and from NOAA. The app redraws and colors this data, so what you see is not official material.</p>
<p>Weather Swirl is not made or approved by NOAA, the National Weather Service, the National Hurricane Center, Deutscher Wetterdienst or Apple.</p>
<h2>What you may do</h2>
<p>You may use the app for yourself on Apple devices you own or control, under these terms and Apple’s <a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/">standard license agreement</a>. Where the two differ, these terms apply as far as the law allows. Do not copy, resell or take the app apart, do not get around the plans, and do not pull data out of it automatically.</p>
<h2>Free use and plans</h2>
<p>The app can be used without paying, and then it shows ads. A plan removes the ads and adds more towns and alerts, advice for the week ahead, more activities, the map up to 5 days ahead, your own limits and more widgets. The app shows what is included and the price before you buy.</p>
<ul>
<li><strong>Weekly, monthly and yearly subscriptions</strong> renew by themselves until you cancel. Your Apple Account is charged within 24 hours before each new period.</li>
<li><strong>Lifetime</strong> is one payment, not a subscription. It keeps the plan’s features open for as long as the app is offered.</li>
<li><strong>Free trial.</strong> Where the App Store offers you one, its length is shown before you start. When it ends the subscription begins and is charged, unless you cancel at least 24 hours before.</li>
<li><strong>Cancel</strong> in the iPhone’s Settings app: tap your name, then Subscriptions. The plan stays open until the end of the period you paid for.</li>
<li><strong>Refunds</strong> are decided by Apple, at <a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a>.</li>
<li><strong>New iPhone.</strong> Open the plans in the app and tap Restore, signed in with the same Apple Account.</li>
</ul>
<h2>No guarantee</h2>
<p>The app depends on services we do not control. They can change, slow down or stop. As far as the law allows, the app is provided as it is, without a promise that it is free of faults or always available.</p>
<h2>Liability</h2>
<p>As far as the law allows, we are not liable for indirect losses, or for losses from decisions made on the basis of a forecast, a map, advice or an alert in the app, or one that did not come. Where liability cannot be excluded, it is limited to what you paid for the app in the twelve months before the claim. Nothing here limits liability that the law does not allow to be limited, such as for death, injury or fraud.</p>
<h2>Your rights as a consumer</h2>
<p>These terms take away none of the rights the law of your country gives you as a consumer.</p>
<h2>Changes and law</h2>
<p>We may change the app and these terms. The date at the top changes with them. A change never applies to a period you have already paid for. The law of the country where the developer is based applies, without affecting your rights as a consumer.</p>
<h2>Contact</h2>
<p><a href="mailto:{mail}">{mail}</a></p>
"""
