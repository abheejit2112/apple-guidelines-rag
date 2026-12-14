import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

import math
import re
from collections import Counter

GUIDELINES_CONTENT = """# Apple App Store Review & Submission Guidelines

## 1. Safety & User-Generated Content
- **Rule 1.1 Objectionable Content:** Apps should not include content that is offensive, insensitive, upsetting, intended to disgust, in exceptionally poor taste, or just plain creepy.
- **Rule 1.1.1 Defamatory or Discriminatory Content:** Apps must not include defamatory, discriminatory, or mean-spirited content, including references or commentary about religion, race, sexual orientation, gender, national/ethnic origin, or other targeted groups, particularly if likely to humiliate, intimidate, or harm a targeted individual or group (professional political satirists and humorists are generally exempt).
- **Rule 1.1.2 Violence & Abuse:** Apps must not include realistic portrayals of people or animals being killed, maimed, tortured, or abused, or content that encourages violence. Enemies in a game cannot solely target a specific race, culture, real government, corporation, or any other real entity.
- **Rule 1.1.3 Weapons & Dangerous Objects:** Apps must not include depictions that encourage illegal or reckless use of weapons and dangerous objects, or facilitate the purchase of firearms or ammunition.
- **Rule 1.1.4 Sexual & Adult Content:** Apps must not include overtly sexual or pornographic material (explicit descriptions or displays of sexual organs or activities intended to stimulate erotic rather than aesthetic or emotional feelings), including hookup apps, pornography, prostitution facilitation, or human trafficking and exploitation.
- **Rule 1.1.5 Inflammatory Religious Content:** Apps must not include inflammatory religious commentary or inaccurate or misleading quotations of religious texts.
- **Rule 1.1.6 False Information & Pranks:** Apps must not include false information and features, including inaccurate device data or trick/joke functionality such as fake location trackers (even if stated as for entertainment purposes). Apps enabling anonymous or prank phone calls or SMS/MMS messaging will be rejected.
- **Rule 1.1.7 Profiting from Crises:** Apps must not include harmful concepts which capitalize or seek to profit on recent or current events, such as violent conflicts, terrorist attacks, and epidemics.
- **Rule 1.2 User-Generated Content (UGC):** Apps enabling users to create, generate, upload, share, or contribute content (including social media, UGC platforms, and AI content creation apps) must include a method for filtering objectionable material before posting, a mechanism to report offensive content with timely responses, the ability to block abusive users, and published developer contact information. Apps used primarily for pornographic content, Chatroulette-style experiences, random/anonymous chat, objectification of real people (such as hot-or-not voting), physical threats, or bullying are prohibited and may be removed without notice; incidental web-based NSFW content must be hidden by default and only enabled via the website. Developers must remove violating content and remediate issues or face removal from the App Store and Apple Developer Program.
- **Rule 1.2.1 Creator Content:** Apps featuring content from non-developer creators (video, articles, audio, casual games) must not change core native app functionality, must follow Guideline 1.2 moderation and Guideline 3.1.1 IAP rules, and must disclose content requiring additional purchases. Under 1.2.1(a), creator apps must identify content exceeding the app's age rating and enforce an age restriction mechanism (verified or declared age) to limit underage access.
- **Rule 1.3 Kids Category:** Kids Category apps must be designed specifically for younger users and must not include external links, purchasing opportunities, or distractions unless behind a parental gate (and must continue meeting Kids Category rules in future updates even if the category is deselected). Kids Category apps must comply with child privacy laws, must not send PII or device info to third parties, and should avoid third-party analytics/advertising (permitted only in limited cases with no IDFA/identifiable data/location/device tracking and human-reviewed contextual ads).
- **Rule 1.4 Physical Harm:** Apps must not behave in a way that risks physical harm to users or others.
- **Rule 1.4.1 Medical Apps:** Medical apps that could provide inaccurate data or be used for diagnosis/treatment receive heightened scrutiny, must disclose data and methodology supporting health measurement accuracy (apps claiming x-rays, blood pressure, body temperature, blood glucose, or blood oxygen using only device sensors are prohibited), must remind users to consult a doctor before medical decisions, and should link regulatory clearance documentation if cleared.
- **Rule 1.4.2 Drug Dosage Calculators:** Drug dosage calculators must come from a drug manufacturer, hospital, university, health insurance company, pharmacy, or approved entity, or receive FDA/international regulatory approval for long-term support and updates.
- **Rule 1.4.3 Substance Use & Controlled Substances:** Apps encouraging tobacco, vape products, illegal drugs, or excessive alcohol (or encouraging minors to consume any of these) are rejected, and facilitating the sale of tobacco or controlled substances (except licensed pharmacies or legal cannabis dispensaries) is prohibited.
- **Rule 1.4.4 DUI Checkpoints & Reckless Driving:** Apps may only display DUI checkpoints published by law enforcement agencies and must never encourage drunk driving or reckless behavior such as excessive speed.
- **Rule 1.4.5 Dangerous Activities & Challenges:** Apps must not urge customers to participate in activities (such as bets or challenges) or use their devices in a way that risks physical harm to themselves or others.
- **Rule 1.5 Developer Information:** Apps and their Support URL must include easy, accurate, up-to-date contact information (especially for classroom apps), and Wallet passes must include valid issuer contact information and be signed with a dedicated certificate assigned to the brand or trademark owner.
- **Rule 1.6 Data Security:** Apps must implement appropriate security measures to ensure proper handling of user information collected under the Apple Developer Program License Agreement and Guidelines (see Guideline 5.1) and prevent unauthorized use, disclosure, or third-party access.
- **Rule 1.7 Reporting Criminal Activity:** Apps for reporting alleged criminal activity must involve local law enforcement and can only be offered in countries or regions where such involvement is active.

## 2. Performance & Technical Completeness
- **Rule 2.1 App Completeness:** Submissions must be final versions with all necessary metadata and fully functional URLs. Placeholder text, broken links, empty screens, and beta/demo apps are rejected.
- **Rule 2.2 Beta Testing:** Demos, betas, and trial versions belong in TestFlight and must not be submitted to the App Store.
- **Rule 2.3 Accurate Metadata:** App descriptions, screenshots, and previews must accurately reflect the core app experience. Do not include placeholder screenshots or misleading pricing claims.
- **Rule 2.5 Software Requirements:** Apps must follow Apple's technical, API, networking, background, UI, and security requirements across all supported platforms.
- **Rule 2.5.1 Public APIs & Intended Framework Use:** Apps may only use public APIs, must run on the currently shipping OS, must phase out deprecated features/frameworks/technologies before future OS removals, and must use APIs and frameworks for their intended purposes while disclosing integration in the app description (for example, HomeKit for home automation and HealthKit for health/fitness integrated with the Health app).
- **Rule 2.5.2 Self-Contained Bundles & Code Execution:** Apps must be self-contained in their bundles, must not read/write outside their designated container, and must not download, install, or execute code that introduces or changes app features or functionality (including other apps). Educational apps teaching/developing/testing executable code may download code only in limited circumstances when not used for other purposes and must make provided source code completely viewable and editable by the user.
- **Rule 2.5.3 Harmful Code & Malware:** Apps transmitting viruses, files, computer code, or programs that may harm or disrupt OS or hardware operation (including Push Notifications and Game Center) are rejected, and egregious or repeated violations can result in removal from the Apple Developer Program.
- **Rule 2.5.4 Multitasking & Background Services:** Multitasking apps may use background services only for intended purposes such as VoIP, audio playback, location, task completion, and local notifications.
- **Rule 2.5.5 IPv6-Only Networks:** Apps must be fully functional on IPv6-only networks.
- **Rule 2.5.6 Web Browsing & Browser Engines:** Apps browsing the web must use WebKit and WebKit JavaScript unless granted an approved entitlement for an alternative browser engine (such as applicable EU or Japan entitlements).
- **Rule 2.5.7 Intentionally Omitted:** Section 2.5.7 is intentionally omitted in the guidelines.
- **Rule 2.5.8 Alternate Desktop or Home Screen Environments:** Apps that create alternate desktop or home screen environments are rejected.
- **Rule 2.5.9 Standard Switches & Native UI Behaviors:** Apps that alter or disable standard hardware switches (such as Volume Up/Down or Ring/Silent) or native UI behaviors—such as blocking links out to other apps or expected system interactions—are rejected.
- **Rule 2.5.10 Intentionally Omitted:** Section 2.5.10 is intentionally omitted in the guidelines.
- **Rule 2.5.11(i) SiriKit & Shortcuts – Intents:** Apps using SiriKit and Shortcuts may only register for intents they can handle without an additional app and that match expected app functionality (for example, a meal planning app should not register a workout-start intent).
- **Rule 2.5.11(ii) SiriKit & Shortcuts – Vocabulary & Aliases:** Plist vocabulary and phrases must match the app and registered Siri intents, and aliases must relate directly to the app or company name rather than generic terms or third-party app/service names.
- **Rule 2.5.11(iii) SiriKit & Shortcuts – Direct Fulfillment & No Ads:** Siri requests and Shortcuts must fulfill directly without inserting ads or marketing in between, asking for disambiguation only when needed to complete the task.
- **Rule 2.5.12 CallKit & SMS Fraud Extensions:** Apps using CallKit or an SMS Fraud Extension may block only confirmed spam numbers, must disclose call/SMS/MMS blocking or spam identification features and block/spam list criteria in marketing text, and must not use accessed data for unrelated purposes (such as tracking, selling/sharing data, or building user profiles).
- **Rule 2.5.13 Facial Recognition Authentication:** Apps using facial recognition for account authentication should use LocalAuthentication (not ARKit or other facial recognition tech) where possible, and must provide an alternate authentication method for users under age 13.
- **Rule 2.5.14 Recording & Activity Logging Consent/Indicators:** Apps must obtain explicit user consent and show clear visual and/or audible indicators when recording, logging, or capturing user activity—including camera, microphone, screen recordings, or other user inputs.
- **Rule 2.5.15 Files App & iCloud Documents Access:** Apps allowing users to view and select files should include items from the Files app and the user's iCloud documents.
- **Rule 2.5.16 Widgets, Extensions, Notifications & App Clips:** Widgets, extensions, and notifications must match the app's content and functionality. Under 2.5.16(a), all App Clip features and functionality must be included in the main app binary, and App Clips cannot contain advertising.
- **Rule 2.5.17 Matter Support:** Apps supporting Matter must use Apple's Matter support framework to initiate pairing, and any non-Apple Matter software component must be Connectivity Standards Alliance (CSA) certified for its target platform.
- **Rule 2.5.18 Display Advertising & Ad Controls:** Display advertising belongs only in the main app binary (not in extensions, App Clips, widgets, notifications, keyboards, or watchOS apps), must fit the app's age rating, must let users view ad-targeting data in-app without leaving the app, must not use sensitive data (such as HealthKit, ClassKit, or Kids Category data) for targeted/behavioral ads, must clearly label interstitial/disruptive ads with easy-to-tap skip/close controls and no deceptive click traps, and must let users report inappropriate or age-inappropriate ads.
- **Rule 2.5.19 No Hidden or Undocumented Features:** Apps must not include hidden, dormant, or undocumented features, and functionality must be clear to users and App Review; hiding undocumented features (including via code obfuscation) can result in App Store removal and Apple Developer Program termination.

## 3. Business, Payments & In-App Purchases
- **Rule 3. Business Model & Pricing Integrity:** Apps may use various monetization models, and any non-obvious business model or in-app purchase flow must be explained clearly in metadata and App Review notes to avoid delays or rejection. Apple will not distribute rip-off apps or irrationally high-priced apps that cheat users, and manipulating reviews or inflating chart rankings via paid, incentivized, filtered, or fake feedback (directly or via third parties) can lead to removal or expulsion from the Apple Developer Program.
- **Rule 3.1.1 In-App Purchase (IAP):** Unlocking features or functionality inside an app—such as subscriptions, in-game currencies, game levels, premium content, or a full version—must use In-App Purchase rather than custom mechanisms like license keys, AR markers, QR codes, or cryptocurrencies/wallets. IAP currencies may be used for developer/creator tipping, purchased credits/currencies cannot expire, restorable IAPs need a restore mechanism, gifted IAP items can only be refunded to the original purchaser (not exchanged), Mac App Store apps may enable plug-ins/extensions outside the App Store, loot boxes must disclose item odds before purchase, digital gift cards/vouchers/coupons for digital goods require IAP (physical gift cards mailed to customers may use other payment methods), free trials on non-subscription apps use a Non-Consumable IAP at Price Tier 0 named "XX-day Trial" with clear duration/post-trial access/charge disclosures, and NFTs may be sold/minted/listed/transferred via IAP or viewed when not unlocking app features (with no external purchase CTAs outside the US storefront).
- **Rule 3.1.1(a) Link to Other Purchase Methods:** Developers may apply for entitlements such as StoreKit External Purchase Link (or Music Streaming Services Entitlement where permitted) in supported storefronts/platforms to link to approved destinations for purchasing digital content/services (including lower-price disclosures), while outside the US storefront and permitted entitlements apps/metadata cannot include buttons, external links, or CTAs directing users to non-IAP purchase methods; misleading marketing, scams, or fraud tied to the entitlement result in App Store removal and potential Developer Program expulsion.
- **Rule 3.1.2 Subscriptions:** Auto-renewable in-app purchase subscriptions are permitted across categories when following Apple's subscription rules.
- **Rule 3.1.2(a) Subscriptions – Permissible Uses:** Auto-renewable subscriptions must deliver ongoing value, last at least 7 days, work across all of the user's devices where the app is available, unlock paid benefits without forcing extra tasks (like social posts, contact uploads, or check-in quotas), preserve existing paid functionality when switching existing apps to subscriptions, clearly disclose free trial terms in App Store Connect, avoid bait-and-switch/scam practices, and follow carrier-bundle approval/termination rules when bundled with new cellular data plans.
- **Rule 3.1.2(b) Subscriptions – Upgrades and Downgrades:** Users must have a seamless upgrade/downgrade flow and must not be able to accidentally subscribe to multiple variations of the same subscription.
- **Rule 3.1.2(c) Subscriptions – Subscription Information:** Apps must clearly explain what the user receives for the price (such as frequency, storage, or service access) before subscribing, in line with Schedule 2 of the Apple Developer Program License Agreement.
- **Rule 3.1.3 Other Purchase Methods:** Permitted non-IAP purchase methods under 3.1.3 generally cannot encourage users inside the app to use non-IAP payment methods (except on the US storefront and as allowed under 3.1.1(a) and 3.1.3(a)), though developers may communicate alternative purchase methods outside the app.
- **Rule 3.1.3(a) Reader Apps:** Reader apps (magazines, newspapers, books, audio, music, video) may let users access previously purchased content/subscriptions, support free-tier account creation and existing-customer account management, and apply for the External Link Account Entitlement (not needed on the US storefront) to link to a developer-owned website for account creation/management.
- **Rule 3.1.3(b) Multiplatform Services:** Multiplatform apps may let users access content, subscriptions, or features (including multi-platform game consumables also offered as IAPs) acquired on other platforms or the developer's website.
- **Rule 3.1.3(c) Enterprise Services:** Apps sold directly to organizations/groups for employees or students (such as enterprise databases or classroom tools) may let enterprise users access previously purchased content/subscriptions, while consumer/single-user/family sales must use IAP.
- **Rule 3.1.3(d) Person-to-Person Services:** Real-time one-to-one person-to-person services (such as tutoring, medical consultations, real estate tours, or fitness training) may use non-IAP payment methods, whereas one-to-few and one-to-many real-time services must use IAP.
- **Rule 3.1.3(e) Goods and Services Outside of the App:** Physical goods and services consumed outside the app (such as physical jewelry, food delivery, or ride-hailing) must use payment methods other than IAP (such as Apple Pay or card entry).
- **Rule 3.1.3(f) Free Stand-alone Apps:** Free stand-alone companion apps to paid web-based tools for VoIP, cloud storage, email, or web hosting do not need IAP if there is no in-app purchasing or external purchase CTAs inside the app.
- **Rule 3.1.3(g) Advertising Management Apps:** Apps solely for advertisers to buy and manage ad campaigns across media types without displaying the ads themselves do not need IAP, whereas digital content or ads consumed/displayed in the app (including social post boosts) must use IAP.
- **Rule 3.1.4 Hardware-Specific Content:** Apps may unlock hardware-dependent features without IAP in limited cases (such as syncing with a telescope), may optionally unlock features with an approved physical product (like a toy) if an IAP option is also available, and must not require purchasing unrelated products or doing ads/marketing to unlock features.
- **Rule 3.1.5(i) Cryptocurrencies – Wallets:** Apps facilitating virtual currency storage must be offered by developers enrolled as an organization.
- **Rule 3.1.5(ii) Cryptocurrencies – Mining:** Apps may not perform cryptocurrency mining on-device unless processing happens off-device (such as cloud-based mining).
- **Rule 3.1.5(iii) Cryptocurrencies – Exchanges:** Apps facilitating cryptocurrency transactions or transmissions on an approved exchange may only be offered where the app holds proper licensing and permissions.
- **Rule 3.1.5(iv) Cryptocurrencies – Initial Coin Offerings:** Apps facilitating ICOs, crypto futures trading, or other crypto-securities/quasi-securities trading must come from established banks, securities firms, FCMs, or approved financial institutions and obey all applicable laws.
- **Rule 3.1.5(v) Cryptocurrencies – Task Rewards:** Cryptocurrency apps may not reward users with currency for completing tasks such as downloading other apps, referring downloads, or posting to social networks.
- **Rule 3.2 Other Business Model Issues:** App Store monetization rules are non-exhaustive and policies may evolve; submissions must follow additional acceptable and unacceptable business model rules.
- **Rule 3.2.1(i) Acceptable – Own Apps Promotion:** Apps may display your own apps for purchase or promotion within the app, provided the app is not merely a catalog of your apps.
- **Rule 3.2.1(ii) Acceptable – Curated Third-Party Apps:** Apps may display or recommend curated third-party apps for a specific approved need (such as health management, aviation, or accessibility) when backed by robust editorial content rather than acting as a mere storefront.
- **Rule 3.2.1(iii) Acceptable – Expiring Rental Content:** Apps may disable access to specific approved rental content (such as films, TV shows, music, or books) after the rental period expires; all other items and services may not expire.
- **Rule 3.2.1(iv) Acceptable – Wallet Passes:** Wallet passes may be used to make or receive payments, transmit offers, or provide identification (such as movie tickets, coupons, and VIP credentials); other uses risk rejection and revocation of Wallet credentials.
- **Rule 3.2.1(v) Acceptable – Insurance Apps:** Insurance apps must be free, legally compliant in distribution regions, and must not use in-app purchase.
- **Rule 3.2.1(vi) Acceptable – Approved Nonprofit Fundraising:** Approved nonprofits may fundraise directly within their own or third-party apps following all guidelines with Apple Pay support, fund-use disclosure, legal compliance, donor tax receipts, review info upon request, and nonprofit verification for listed charities on multi-nonprofit platforms.
- **Rule 3.2.1(vii) Acceptable – Peer-to-Peer Monetary Gifts:** Apps may let individual users give an optional monetary gift to another individual without IAP if 100% of funds go to the recipient, whereas gifts tied at any point to digital content or services must use IAP.
- **Rule 3.2.1(viii) Acceptable – Financial Trading, Investing & Money Management:** Apps for financial trading, investing, or money management must be submitted by the financial institution providing the service and hold required local licenses and permissions.
- **Rule 3.2.2(i) Unacceptable – App Store-Like or General Catalogs:** Creating an interface to display third-party apps, extensions, or plug-ins similar to the App Store or as a general-interest collection is not permitted.
- **Rule 3.2.2(ii) Intentionally Omitted:** Section 3.2.2(ii) is intentionally omitted in the guidelines.
- **Rule 3.2.2(iii) Unacceptable – Fake Ad Metrics & Ad-Heavy Apps:** Artificially inflating ad impressions or click-throughs, or building apps designed predominantly for the display of ads, is not permitted.
- **Rule 3.2.2(iv) Unacceptable – Unauthorized Charity / Fundraiser Collection:** Unless an approved nonprofit or permitted under 3.2.1(vi), apps cannot collect funds in-app for charities/fundraisers; such apps must be free on the App Store and collect funds only outside the app (such as via Safari or SMS).
- **Rule 3.2.2(v) Unacceptable – Arbitrary Access Restrictions:** Arbitrarily restricting who may use the app—such as by location or carrier—is not permitted.
- **Rule 3.2.2(vi) Intentionally Omitted:** Section 3.2.2(vi) is intentionally omitted in the guidelines.
- **Rule 3.2.2(vii) Unacceptable – Manipulating Visibility or Rank:** Artificially manipulating a user's visibility, status, or rank on other services is not permitted unless allowed by that service's Terms and Conditions.
- **Rule 3.2.2(viii) Unacceptable – Binary Options & Unlicensed Derivatives:** Binary options trading apps are not permitted on the App Store (consider a web app instead), and CFD or other derivative (such as FOREX) trading apps must be properly licensed in all available jurisdictions.
- **Rule 3.2.2(ix) Unacceptable – Personal Loan Terms & APR Limits:** Personal loan apps must clearly and conspicuously disclose all loan terms (including equivalent maximum APR and payment due date), must not charge a maximum APR above 36% (including costs and fees), and must not require repayment in full in 60 days or less.
- **Rule 3.2.2(x) Unacceptable – Forced Store Ratings, Reviews or Downloads:** Apps must not force users to rate/review the app, download other apps, or do other store actions to access functionality, content, or use of the app (though in-app actions like completing a level or watching an ad may be incentivized).

## 4. Design & Minimum Functionality
- **Rule 4. Design Standards & Ongoing Quality:** Apps should be simple, refined, innovative, and easy to use, and must be kept updated so they remain functional and engaging; apps that stop working or offer a degraded experience may be removed from the App Store at any time.
- **Rule 4.1(a) Copycats – Original Ideas:** Create original ideas rather than copying popular App Store apps or making minor changes to another app's name or UI to pass it off as your own, which risks intellectual property claims and harms App Store navigation and fairness to other developers.
- **Rule 4.1(b) Copycats – Impersonation:** Submitting apps that impersonate other apps or services violates the Developer Code of Conduct and can result in removal from the Apple Developer Program.
- **Rule 4.1(c) Copycats – Third-Party Trademarks & Branding:** Apps cannot use another developer's icon, brand, or product name in the app's icon or name without the developer's approval.
- **Rule 4.2 Minimum Functionality:** Apps must include features, content, and UI beyond a repackaged website, provide lasting entertainment value or adequate utility, and feel genuinely "app-like"—songs or movies belong on the iTunes Store, and books or game guides belong on the Apple Books Store.
- **Rule 4.2.1 ARKit Experiences:** Apps using ARKit must deliver rich, integrated augmented reality experiences rather than merely dropping a model into an AR view or replaying an animation.
- **Rule 4.2.2 Beyond Catalogs & Aggregators:** Aside from catalogs, apps should not primarily be marketing materials, advertisements, web clippings, content aggregators, or collections of links.
- **Rule 4.2.3(i) Standalone Operation:** Apps should work on their own without requiring installation of another app to function.
- **Rule 4.2.3(ii) Initial Launch Resource Downloads:** If an app needs to download additional resources to function on initial launch, it must disclose the download size and prompt users before downloading.
- **Rule 4.2.4 Intentionally Omitted:** Section 4.2.4 is intentionally omitted in the guidelines.
- **Rule 4.2.5 Intentionally Omitted:** Section 4.2.5 is intentionally omitted in the guidelines.
- **Rule 4.2.6 Commercialized Templates & App Generators:** Apps built from a commercialized template or app generation service are rejected unless submitted directly by the content provider; template/generation services must not submit on behalf of clients, should provide tools for customized, unique customer experiences, or use a single binary picker/aggregator model (such as a restaurant finder or event app with separate entries).
- **Rule 4.2.7(a) Remote Desktop Clients – Host Ownership & LAN:** Remote desktop clients mirroring specific software/services rather than a generic host screen mirror must connect only to a user-owned personal computer or dedicated game console, with both host and client on a local LAN network.
- **Rule 4.2.7(b) Remote Desktop Clients – Host Execution & Limited APIs:** Mirrored software/services must execute and render on the host device screen and must not use APIs or platform features beyond what is required to stream the Remote Desktop.
- **Rule 4.2.7(c) Remote Desktop Clients – Host Account Management:** All account creation and management must be initiated from the host device.
- **Rule 4.2.7(d) Remote Desktop Clients – Non-Store UI & Host Transactions:** The client UI must not resemble an iOS or App Store view, act as a store interface, or browse/select/purchase unlicensed software, though transactions inside mirrored software do not need IAP if processed on the host device.
- **Rule 4.2.7(e) Remote Desktop Clients – No Cloud Thin Clients:** Thin clients for cloud-based apps are not appropriate for the App Store.
- **Rule 4.3(a) Spam – Multiple Bundle IDs & Variants:** Do not create multiple Bundle IDs for the same app (such as separate city map apps instead of a single worldwide map app with search); handle location, sports team, university, or similar variations inside a single app (for example via in-app purchase).
- **Rule 4.3(b) Spam – Indistinguishable & Low-Effort Apps:** Do not submit apps indistinguishable from widely available or popular apps; established categories (dating, flashlight, sound effects, wallpaper, simple timers, fortune telling) require a meaningfully different or improved experience and risk removal if unmaintained/unpopular, while low-effort/mediocre apps (drinking games, Kama Sutra, fart, burp apps) add no value and repeated submissions risk removal from the Apple Developer Program.
- **Rule 4.4 Extensions:** Apps hosting or containing extensions must follow App Extension, Safari app extension, or Safari web extension documentation, include helpful functionality (such as help screens and settings where possible), disclose available extensions accurately in marketing text, and keep extensions free of marketing, advertising, or in-app purchases.
- **Rule 4.4.1 Keyboard Extensions:** Keyboard extensions must provide keyboard input functionality, follow Sticker guidelines if using images/emoji, offer a way to switch to the next keyboard, work without full network access or requiring full access, and collect user activity only to improve keyboard functionality on-device; they must not launch other apps besides Settings or repurpose keys (such as holding Return to launch the camera).
- **Rule 4.4.2 Safari Extensions:** Safari extensions must run on the current Safari version on the relevant Apple OS, must not interfere with System or Safari UI elements, must never include malicious or misleading content/code (violations risk Apple Developer Program removal), and should not request access to more websites than strictly necessary.
- **Rule 4.4.3 Intentionally Omitted:** Section 4.4.3 is intentionally omitted in the guidelines.
- **Rule 4.5.1 Apple Sites & Services – RSS vs. Scraping:** Apps may use approved Apple RSS feeds (such as iTunes Store RSS feeds) but must not scrape Apple sites (apple.com, iTunes Store, App Store, App Store Connect, developer portal, etc.) or build rankings from scraped Apple site data.
- **Rule 4.5.2(i) Apple Music – MusicKit Playback & Monetization:** MusicKit on iOS lets users play Apple Music and local music natively with user permission, requiring user-initiated playback and standard media controls (play, pause, skip), prohibiting payment or indirect monetization of Apple Music access (IAP, ads, user info requests), and banning downloading, uploading, or sharing MusicKit music files except as documented.
- **Rule 4.5.2(ii) Apple Music – Rights, Licenses & Cover Art:** MusicKit APIs do not replace direct rights/licenses (such as synchronization or adaptation rights for specific moments or shareable media), cover art/metadata may only be used with music playback/playlists or functional screenshots (not marketing/ads without rights-holder permission), and Apple Music Identity Guidelines must be followed.
- **Rule 4.5.2(iii) Apple Music – User Data Privacy:** Apps accessing Apple Music user data (such as playlists and favorites) must disclose this in the purpose string and must not share data with third parties except to support/improve the app experience, identify users/devices, or target ads.
- **Rule 4.5.3 Apple Services – Anti-Spam, Phishing & Game Center IDs:** Do not use Apple services (Game Center, Push Notifications, Live Activities, etc.) to spam, phish, or send unsolicited messages, and do not reverse lookup, trace, relate, associate, mine, harvest, or exploit Game Center Player IDs, aliases, or info—violations risk removal from the Apple Developer Program.
- **Rule 4.5.4 Push Notifications:** Push notifications must not be required for core app functionality, must not carry sensitive personal or confidential data, and must not be used for promotions or direct marketing unless users explicitly opt in via in-app UI consent language with an in-app opt-out option (abuse risks privilege revocation).
- **Rule 4.5.5 Game Center Player IDs:** Use Game Center Player IDs only as approved by Game Center terms and never display them in the app or to third parties.
- **Rule 4.5.6 Apple Emoji:** Apps may use Unicode characters rendering as Apple emoji in the app and metadata, but must not use Apple emoji on other platforms or embed Apple emoji directly in the app binary.
- **Rule 4.6 Intentionally Omitted:** Section 4.6 is intentionally omitted in the guidelines.
- **Rule 4.7 Mini Apps, Mini Games, Streaming Games, Chatbots, Plug-Ins & Emulators:** Apps may offer non-binary-embedded software—HTML5/JS mini apps and mini games, streaming games, chatbots, plug-ins, and retro game console/PC emulator game downloads—provided the developer ensures full guideline and legal compliance and follows rules 4.7.1 through 4.7.5.
- **Rule 4.7.1 Non-Embedded Software – Privacy, Moderation & IAP:** Software offered under 4.7 must follow privacy rules (including Guideline 5.1 on data, kids' data, and health data), include objectionable-content filtering, content reporting with timely responses, and user blocking, and follow Guideline 3.1 for digital goods/services.
- **Rule 4.7.2 Non-Embedded Software – Native APIs:** Apps must not extend or expose native platform APIs or technologies to non-embedded software without prior permission from Apple.
- **Rule 4.7.3 Non-Embedded Software – Data & Permission Isolation:** Apps must not share data or privacy permissions with any individual software offered inside the app without explicit user consent in each instance.
- **Rule 4.7.4 Non-Embedded Software – Index & Universal Links:** Apps must provide an index of available software and metadata with universal links leading to all offered software.
- **Rule 4.7.5 Non-Embedded Software – Age Rating & Underage Restrictions:** Apps must let users identify software exceeding the app's age rating and enforce an age restriction mechanism (verified or declared age) to limit access by underage users.
- **Rule 4.8 Login Services:** Apps using third-party/social login (Facebook, Google Sign-In, X, LinkedIn, Amazon, WeChat, etc.) for a primary account must also offer an equivalent login service that limits data to name and email, lets users keep their email private, and does not collect app interactions for advertising without consent—unless an exemption applies (company's own account system, alternative marketplace login, education/enterprise account login, government/industry citizen ID/eID, or direct third-party service client sign-in).
- **Rule 4.9 Apple Pay:** Apps using Apple Pay must show all material purchase info before sale, follow Apple Pay marketing and HIG rules, and for recurring payments disclose renewal term length & continuation until canceled, period deliverables, actual billed charges, and how to cancel.
- **Rule 4.10 Monetizing Built-In Capabilities:** Apps must not monetize built-in hardware/OS capabilities (such as Push Notifications, camera, or gyroscope) or Apple services/technologies (such as Apple Music access, iCloud storage, or Screen Time APIs).

## 5. Legal & Privacy
- **Rule 5. Legal Compliance & Severe Violations:** Apps must comply with all local laws wherever they are made available, and apps that solicit, promote, or encourage criminal or clearly reckless behavior are rejected; extreme cases such as facilitating human trafficking or child exploitation result in notifying authorities, App Store removal, and alternative distribution blocks.
- **Rule 5.1 Privacy & Data Protection:** Apps must handle personal data with care in compliance with privacy best practices, applicable laws, the Apple Developer Program License Agreement, and customer expectations.
- **Rule 5.1.1(i) Data Collection & Storage – Privacy Policies:** All apps must include an easily accessible Privacy Policy link in both App Store Connect metadata and inside the app, explicitly stating what data is collected, how it is collected, all uses of that data, that third parties (analytics, ad networks, SDKs, parents/subsidiaries/related entities) provide equal data protection, and data retention/deletion policies plus how users can revoke consent or request deletion.
- **Rule 5.1.1(ii) Data Collection & Storage – Permission & Consent:** Apps collecting user or usage data (even if anonymous at or immediately after collection) must obtain user consent, must not make paid functionality dependent on granting data access, must provide an easy way to withdraw consent, must write clear and complete purpose strings, and must comply with all terms of GDPR or similar laws when relying on legitimate interest without consent.
- **Rule 5.1.1(iii) Data Collection & Storage – Data Minimization:** Apps should only request access to data relevant to core functionality, collect/use only data required for the task, and use out-of-process pickers or share sheets instead of full access to protected resources like Photos or Contacts wherever possible.
- **Rule 5.1.1(iv) Data Collection & Storage – Access & Alternatives:** Apps must respect user permission settings without manipulating, tricking, or forcing users into unnecessary data access (such as requiring microphone access to upload photos) and should provide alternatives when consent is declined (such as manual address entry if Location is declined).
- **Rule 5.1.1(v) Data Collection & Storage – Account Sign-In & Account Deletion:** Apps without significant account-based features must allow use without login; apps supporting account creation must offer in-app account deletion; apps may not require personal info unless directly relevant to core functionality or required by law; apps whose core functionality is unrelated to a specific social network must allow access without social login, provide an in-app mechanism to revoke social credentials and disable data access, avoid storing social tokens/credentials off-device, and use them only to connect directly from the app while in use.
- **Rule 5.1.1(vi) Data Collection & Storage – Surreptitious Password/Data Discovery:** Developers using apps to surreptitiously discover passwords or other private data are removed from the Apple Developer Program.
- **Rule 5.1.1(vii) Data Collection & Storage – SafariViewController:** SafariViewController must be used to visibly present information without being hidden or obscured by other views/layers, and apps may not use SafariViewController to track users without their knowledge and consent.
- **Rule 5.1.1(viii) Data Collection & Storage – Compiling External Personal Information:** Apps that compile personal information from any source not directly from the user or without explicit user consent (even public databases) are not permitted on the App Store or alternative distribution.
- **Rule 5.1.1(ix) Data Collection & Storage – Regulated Fields & Legal Entities:** Apps providing services in highly regulated fields (such as banking/financial services, healthcare, gambling, legal cannabis, air travel, and crypto exchanges) or requiring sensitive user information must be submitted by a legal entity providing the services rather than an individual developer, and legal cannabis sale apps must be geo-restricted to legal jurisdictions.
- **Rule 5.1.1(x) Data Collection & Storage – Optional Basic Contact Information:** Apps may request basic contact information (such as name and email address) only if optional for the user, features/services are not conditional on providing it, and the request complies with all other guidelines including children's data rules.
- **Rule 5.1.2(i) Data Use & Sharing – Consent, Third Parties, AI & System Features:** Do not use, transmit, or share personal data without permission unless permitted by law; disclose how/where data is used and shared with third parties (including third-party AI) and get explicit permission first; share app data with third parties only to improve the app or serve ads under the Apple Developer Program License Agreement; get explicit ATT consent before tracking; never require enabling system features (push notifications, location services, tracking) for app access/functionality or monetary/item rewards (like gift cards or codes); unconsented sharing or privacy-law violations risk removal from sale and Apple Developer Program removal.
- **Rule 5.1.2(ii) Data Use & Sharing – Purpose Limitation:** Data collected for one purpose may not be repurposed without further consent unless explicitly permitted by law.
- **Rule 5.1.2(iii) Data Use & Sharing – No Profiling or Re-Identification:** Apps must not surreptitiously build user profiles or attempt, facilitate, or encourage identifying anonymous users or reconstructing profiles from Apple APIs or anonymized/aggregated/non-identifiable data.
- **Rule 5.1.2(iv) Data Use & Sharing – Contacts, Photos & Installed Apps:** Do not use Contacts, Photos, or other data APIs to build a contact database for yourself or third-party sale/distribution, and do not collect installed-app lists for analytics, advertising, or marketing.
- **Rule 5.1.2(v) Data Use & Sharing – Individualized Contact Outreach:** Do not contact people using Contacts or Photos data except at the user's explicit individualized initiative—no Select All or defaulting all contacts—and show a clear preview of how the message will appear to the recipient (such as message text and sender appearance) before sending.
- **Rule 5.1.2(vi) Data Use & Sharing – Sensitive & Sensor/Mapping APIs:** Data from HomeKit, HealthKit, Clinical Health Records, MovementDisorder APIs, ClassKit, or depth/facial mapping tools (ARKit, Camera APIs, Photo APIs) may not be used for marketing, advertising, or use-based data mining (including by third parties).
- **Rule 5.1.2(vii) Data Use & Sharing – Apple Pay Data:** Apps using Apple Pay may share user data obtained via Apple Pay with third parties only to facilitate or improve delivery of goods and services.
- **Rule 5.1.3(i) Health & Health Research – Permitted Uses & Disclosures:** Do not use or disclose health, fitness, or medical research data (Clinical Health Records, HealthKit, Motion and Fitness, MovementDisorder APIs, or health human subject research) for advertising, marketing, or use-based data mining other than improving health management or permitted health research with permission; benefit-providing apps (such as reduced insurance premiums) may use health/fitness data directly for the user if submitted by the benefit provider without third-party sharing, and collected health data from the device must be disclosed.
- **Rule 5.1.3(ii) Health & Health Research – Accuracy & No iCloud Storage:** Apps must not write false or inaccurate data into HealthKit or other medical research/health management apps and must not store personal health information in iCloud.
- **Rule 5.1.3(iii) Health & Health Research – Participant Consent:** Health-related human subject research requires consent from participants (or parents/guardians for minors) covering (a) nature, purpose, and duration, (b) procedures, risks, and benefits, (c) confidentiality, data handling, and third-party sharing, (d) a point of contact, and (e) the withdrawal process.
- **Rule 5.1.3(iv) Health & Health Research – Ethics Review Board Approval:** Health-related human subject research requires approval from an independent ethics review board, with proof provided upon request.
- **Rule 5.1.4(a) Kids – Child Privacy Laws, Birthdate/Parental Info & No Tracking/Ads:** Handle kids' personal data carefully under COPPA, GDPR, and applicable laws; request birthdate and parental contact info only to comply with such laws while providing useful functionality or entertainment regardless of age; avoid third-party analytics or ads in apps intended primarily for kids.
- **Rule 5.1.4(b) Kids – Limited Analytics/Ads, Minor Data & Non-Kids Metadata:** Limited third-party analytics/ads in kids' apps must follow Guideline 1.3; apps in the Kids Category or collecting/transmitting/sharing minor personal info or persistent identifiers with such info must have a privacy policy and obey children's privacy laws (note that a Kids Category parental gate is not the same as statutory parental consent); per 2.3.8, "For Kids" / "For Children" is reserved for the Kids Category and non-Kids apps must not imply a child main audience in name, subtitle, icon, screenshots, or description.
- **Rule 5.1.5 Location Services:** Use Location Services only when directly relevant to app features/services; do not use location-based APIs for emergency services or autonomous control of vehicles, aircraft, or other devices (except small devices like lightweight drones/toys or remote-control car alarms); notify and obtain consent before collecting, transmitting, or using location data; and explain the purpose in the app per the Human Interface Guidelines.
- **Rule 5.2 Intellectual Property:** Include only content you created or are licensed to use, as unauthorized content risks removal and infringing third-party apps can be reported via Apple's IP infringement web form.
- **Rule 5.2.1 Intellectual Property – Generally:** Do not use protected third-party trademarks, copyrighted works, or patented ideas without permission, avoid misleading/false/copycat representations or names in bundle or developer names, and submit apps through the owner or licensed legal entity.
- **Rule 5.2.2 Intellectual Property – Third-Party Sites/Services:** Ensure you are explicitly permitted under a third party's terms of use before using, accessing, monetizing access to, or displaying its content, with authorization provided upon request.
- **Rule 5.2.3 Intellectual Property – Audio/Video Downloading:** Do not facilitate illegal file sharing or save, convert, or download media from third-party sources (such as Apple Music, YouTube, SoundCloud, Vimeo) without explicit authorization, verify streaming compliance with terms of use, and provide authorization upon request.
- **Rule 5.2.4(a) Intellectual Property – Apple Endorsements:** Do not suggest or imply that Apple supplies the app or endorses its quality or functionality.
- **Rule 5.2.4(b) Intellectual Property – Editor's Choice Badge:** Apple applies the "Editor's Choice" badge automatically when an app is selected.
- **Rule 5.2.5 Intellectual Property – Apple Products:** Avoid confusingly similar Apple products, interfaces (such as Finder), apps (such as App Store, iTunes Store, Messages), or ad themes; do not include Apple emoji in apps or extensions (including keyboards and Sticker packs); do not use iTunes/Apple Music previews for entertainment value or without a link to iTunes/Apple Music; do not display Activity rings resembling the Activity control for Move/Exercise/Stand; and follow WeatherKit attribution rules when showing Apple Weather data.
- **Rule 5.3 Gaming, Gambling, and Lotteries:** Vet local legal obligations everywhere the app is available and expect extra review time before offering gaming, gambling, or lotteries.
- **Rule 5.3.1 Sweepstakes & Contests:** Sweepstakes and contests must be sponsored by the app developer.
- **Rule 5.3.2 Sweepstakes, Contests & Raffles Rules:** Official rules for sweepstakes, contests, and raffles must be presented in-app and state clearly that Apple is not a sponsor or involved in any manner.
- **Rule 5.3.3 Real Money Gaming & IAP:** Apps may not use in-app purchase to buy credit or currency for real money gaming of any kind.
- **Rule 5.3.4 Real Money Gaming & Lotteries:** Real money gaming (sports betting, poker, casino games, horse racing) or lotteries require local licensing/permissions, geo-restriction to permitted locations, and free App Store distribution; illegal gambling aids (including card counters) are prohibited, and lotteries must involve consideration, chance, and a prize.
- **Rule 5.4 VPN Apps:** VPN apps must use NEVPNManager, be offered by an organization developer, disclose collected data and usage on-screen before purchase/use, never sell/use/disclose data to third parties (committed in the privacy policy), obey local laws, and include license info in App Review Notes where required (while approved parental control, content blocking, and security apps may also use NEVPNManager, with non-compliance risking App Store removal, alternative distribution blocks, and Developer Program removal).
- **Rule 5.5 Mobile Device Management (MDM):** MDM apps require Apple capability approval, must come from commercial enterprises, educational institutions, government agencies, or limited parental-control/security providers, declare data collection/usage on-screen before purchase/use, obey applicable laws, never sell/use/disclose data to third parties (committed in the privacy policy, with limited performance-only third-party analytics permitted without user/device/other-app data), cover configuration profiles, and risk App Store removal, alternative distribution blocks, and Developer Program removal for non-compliance.
- **Rule 5.6 Developer Code of Conduct:** Treat everyone respectfully in review replies, support, and App Store Connect; avoid harassment, discrimination, intimidation, or bullying; never rip off, trick, force data sharing, hike prices deceptively, or charge for undelivered features/content; repeated manipulative/misleading/fraudulent conduct terminates Developer Program membership (with account restoration possible only via an approved written remediation plan and confirmed changes).
- **Rule 5.6.1 App Store Reviews:** Respond respectfully and stay focused on the customer's comment without personal info, spam, or marketing, and use Apple's in-app review API rather than custom review prompts.
- **Rule 5.6.2 Developer Identity:** Provide truthful, relevant, up-to-date, and verifiable developer, business, and offering information on the App Store and alternative distribution.
- **Rule 5.6.3 Discovery Fraud:** Do not manipulate App Store charts, search, reviews, or referrals.
- **Rule 5.6.4 App Quality:** Maintain high-quality content, services, and experiences, as excessive negative reviews, user reports, or refund requests can factor into Developer Code of Conduct compliance.
- **App Review Credentials:** If an app requires login, you must provide a working demo account username, password, and any OTP/2FA bypass instructions in App Store Connect Review Notes.
"""

STOPWORDS = {
    # Articles, conjunctions, prepositions, pronouns, auxiliaries
    "a", "an", "the", "and", "or", "but", "if", "while", "because", "as", "until", "since",
    "for", "of", "in", "on", "at", "by", "from", "with", "without", "into", "onto", "to",
    "over", "under", "above", "below", "between", "among", "through", "during", "before", "after",
    "out", "off", "up", "down", "about", "around", "against", "along", "across", "behind", "beside",
    "beyond", "inside", "outside", "within", "upon", "via", "per",
    "i", "me", "my", "mine", "myself", "we", "us", "our", "ours", "ourselves",
    "you", "your", "yours", "yourself", "yourselves", "he", "him", "his", "himself",
    "she", "her", "hers", "herself", "it", "its", "itself", "they", "them", "their", "theirs", "themselves",
    "what", "which", "who", "whom", "whose", "when", "where", "why", "how",
    "this", "that", "these", "those", "here", "there", "such", "both", "each", "either", "neither",
    "all", "any", "some", "no", "nor", "not", "only", "own", "same", "so", "than", "too", "very",
    "just", "now", "then", "once", "ever", "even", "also", "still", "already", "yet", "again",
    "is", "am", "are", "was", "were", "be", "been", "being",
    "have", "has", "had", "having", "do", "does", "did", "doing",
    "will", "would", "shall", "should", "can", "could", "may", "might", "must",
    # Conversational / question / search filler words
    "explain", "tell", "describe", "give", "show", "clarify", "define", "detail", "details",
    "list", "check", "verify", "find", "search", "look", "get", "got", "getting", "provide",
    "share", "mention", "state", "say", "says", "said", "ask", "asked", "asking", "answer", "answers",
    "please", "pls", "plz", "help", "kindly", "thanks", "thank", "ok", "okay", "sure",
    "need", "needs", "needed", "want", "wants", "wanted", "know", "knowing", "knew",
    "see", "seen", "saw", "think", "thought", "suppose", "mean", "means", "meaning",
    "more", "most", "much", "many", "few", "less", "least", "lot", "lots", "bit", "thing", "things",
    "stuff", "way", "ways", "part", "parts", "case", "cases", "example", "examples", "info", "information",
    "issue", "issues", "problem", "problems", "error", "errors", "rejection", "rejected", "happen", "happens",
    "cause", "causes", "caused", "causing", "reason", "reasons", "regarding", "concerning", "related",
    "rule", "rules", "guideline", "guidelines", "section", "sections", "policy", "policies", "term", "terms",
    "u", "ur", "urs", "im", "ive", "id", "ill", "dont", "doesnt", "didnt", "cant", "couldnt", "wont", "wouldnt", "isnt", "arent"
}

QUERY_SYNONYMS = {
    # Copycats, impersonation & templates
    "copy cat": "copycat",
    "copy-cat": "copycat",
    "look alike": "copycat",
    "lookalike": "copycat",
    "impersonate": "copycat",
    "impersonation": "copycat",
    "knockoff": "copycat",
    "knock-off": "copycat",
    "clone": "copycat",
    "cloning": "copycat",
    "template": "copycat",
    "templates": "copycat",

    # Platform & store terms
    "playstore": "google play",
    "play store": "google play",
    "appstore": "app store",
    "app-store": "app store",
    "test flight": "testflight",
    "app store connect": "appstoreconnect",

    # Payments, IAP, subscriptions & external gateways
    "in app purchase": "iap",
    "in-app purchase": "iap",
    "in app purchases": "iap",
    "in-app purchases": "iap",
    "subscription": "subscriptions",
    "auto renewable": "auto-renewable",
    "auto-renewable": "subscriptions",
    "recurring payment": "subscriptions",
    "recurring payments": "subscriptions",
    "payment gateway": "payment",
    "razorpay": "payment",
    "stripe": "payment",
    "applepay": "apple pay",

    # Privacy, permissions, account deletion & kids/location
    "delete account": "account deletion",
    "account delete": "account deletion",
    "remove account": "account deletion",
    "privacy policy": "privacy",
    "data collection": "privacy",
    "user data": "privacy",
    "personal data": "privacy",
    "app tracking transparency": "att",
    "tracking permission": "att",
    "gps": "location",
    "geolocation": "location",
    "kids": "children",
    "kid": "children",
    "parental gate": "children",
    "coppa": "children",

    # Design, webviews, login & extensions
    "web view": "webview",
    "web-view": "webview",
    "web wrapper": "webview",
    "sign in with apple": "login",
    "apple sign in": "login",
    "apple sign-in": "login",
    "social login": "login",
    "push notification": "push notifications",
    "push": "push notifications",

    # Review, metadata & completeness
    "demo login": "demo account",
    "test account": "demo account",
    "review notes": "notes for review",
    "what's new": "whats new",
    "whats new": "release notes",
    "age rating": "rating",
}

OTHER_PLATFORM_KEYWORDS = {
    "google play", "play console", "android", "apk", "aab"
}


def normalize_query(text: str) -> str:
    q = text.lower()
    for phrase, repl in QUERY_SYNONYMS.items():
        q = re.sub(rf"\b{re.escape(phrase)}\b", repl, q)
    return q


def stem(word: str) -> str:
    word = re.sub(r"[^a-z0-9]", "", word.lower())
    if len(word) > 4 and word.endswith("ies"):
        return word[:-3] + "y"
    for suffix in ("ing", "ed", "s"):
        if word.endswith(suffix) and len(word) > len(suffix) + 2:
            return word[:-len(suffix)]
    return word


def text_to_vec(text: str) -> Counter:
    normalized = normalize_query(text)
    tokens = [stem(w) for w in re.findall(r"[A-Za-z0-9]+", normalized) if w.lower() not in STOPWORDS]
    return Counter(t for t in tokens if t)


def cosine_sim(vec1: Counter, vec2: Counter) -> float:
    common = set(vec1.keys()) & set(vec2.keys())
    dot = sum(vec1[w] * vec2[w] for w in common)
    mag1 = math.sqrt(sum(v**2 for v in vec1.values()))
    mag2 = math.sqrt(sum(v**2 for v in vec2.values()))
    return round(dot / (mag1 * mag2), 3) if mag1 and mag2 else 0.0


def load_and_chunk_guidelines(markdown_text: str = GUIDELINES_CONTENT):
    lines = markdown_text.strip().splitlines()

    chunks = []
    current_section = "General"
    for line in lines:
        line = line.strip()
        if line.startswith("## "):
            current_section = line.replace("## ", "")
        elif line.startswith("- "):
            clean_text = line[2:].replace("**", "")
            full_chunk = f"[{current_section}] {clean_text}"
            chunks.append({
                "section": current_section,
                "platform": "apple_app_store",
                "text": full_chunk,
                "vector": text_to_vec(full_chunk)
            })
    return chunks


RULE_ID_PATTERN = re.compile(r"\b(\d+\.\d+(?:\.\d+)?(?:\([a-z0-9ivx]+\))?)\b", re.IGNORECASE)
OMITTED_QUERY_TERMS = {"omitted", "intentionally omitted", "missing section"}


def extract_rule_ids(query: str) -> list[str]:
    return [m.group(1).lower() for m in RULE_ID_PATTERN.finditer(query)]


def extract_chunk_rule_id(chunk_text: str) -> str:
    m = re.search(r"\bRule\s+(\d+\.\d+(?:\.\d+)?(?:\([a-z0-9ivx]+\))?)\b", chunk_text, re.IGNORECASE)
    return m.group(1).lower() if m else ""


def is_citation_only_query(query: str, rule_ids: list[str]) -> bool:
    if not rule_ids:
        return False
    cleaned = query.lower()
    for rid in rule_ids:
        cleaned = re.sub(rf"\b{re.escape(rid)}\b", " ", cleaned)
    tokens = [
        stem(w)
        for w in re.findall(r"[A-Za-z0-9]+", normalize_query(cleaned))
        if w.lower() not in STOPWORDS and len(w) > 1
    ]
    return len(tokens) == 0


def compute_semantic_score(query: str, q_vec: Counter, item: dict) -> float:
    base = cosine_sim(q_vec, item["vector"])
    if base == 0.0:
        return 0.0
    norm_q_tokens = {
        stem(w)
        for w in re.findall(r"[A-Za-z0-9]+", normalize_query(query))
        if w.lower() not in STOPWORDS and len(w) > 2
    }
    chunk_tokens = set(item["vector"].keys())
    overlap = len(norm_q_tokens & chunk_tokens)
    boost = min(0.08, overlap * 0.015)
    return round(min(1.0, base + boost), 3)


GREETING_WORDS = {
    "hi", "hello", "hey", "greetings", "good", "morning", "afternoon", "evening",
    "ok", "okay", "sure", "got", "it", "fine", "alright", "allright"
}
FAREWELL_WORDS = {
    "bye", "bbye", "byebye", "goodbye", "goodbyes", "cya", "cyu", "ttyl", "tc",
    "see", "you", "u", "ya", "later", "soon", "tomorrow", "around", "next", "time",
    "take", "care", "cheers", "peace", "out", "catch", "talk", "speak", "chat",
    "buddy", "bro", "dude", "mate", "friend", "man", "guys", "team",
    "have", "a", "an", "nice", "good", "great", "wonderful", "safe",
    "day", "night", "goodnight", "evening", "weekend", "week", "rest", "of", "your",
    "until", "till", "then", "signing", "off", "logging", "done", "for", "today", "now"
}
FAREWELL_TRIGGERS = {
    "bye", "bbye", "byebye", "goodbye", "goodbyes", "cya", "cyu", "ttyl", "tc",
    "later", "soon", "cheers", "goodnight"
}
FAREWELL_PHRASES = (
    "see you",
    "see u",
    "see ya",
    "catch you",
    "catch u",
    "catch ya",
    "talk to you",
    "talk to u",
    "talk soon",
    "talk later",
    "speak soon",
    "speak later",
    "take care",
    "peace out",
    "have a good",
    "have a nice",
    "have a great",
    "have a wonderful",
    "good night",
    "until next time",
    "till next time",
    "signing off",
    "logging off",
    "done for today",
    "that's all",
    "thats all",
    "all good now",
)
GRATITUDE_WORDS = {
    "thanks", "thank", "thx", "ty", "awesome", "great", "nice", "cool", "perfect",
    "helpful", "appreciate", "appreciated", "much", "so", "very", "for", "helping",
    "help", "you", "your"
}
WELLBEING_EXTRA_WORDS = {
    "how", "are", "is", "it", "going", "doing", "everything", "alright", "allright",
    "what's", "whats", "up", "sup", "r", "u"
}
WELLBEING_PHRASES = (
    "how are you",
    "how you doing",
    "how r u",
    "how u doing",
    "how is it going",
    "hows it going",
    "how's it going",
    "is everything alright",
    "is everything allright",
    "everything alright",
    "everything allright",
    "you doing well",
    "what's up",
    "whats up",
    "sup",
)
USER_UNWELL_EXTRA_WORDS = {
    "i", "im", "i'm", "am", "not", "feeling", "feel", "well", "sick", "ill",
    "unwell", "under", "the", "weather", "headache", "fever", "tired", "exhausted",
    "so", "very", "really", "pretty", "today", "right", "now"
}
USER_UNWELL_PHRASES = (
    "not feeling well",
    "not well",
    "feeling sick",
    "feel sick",
    "feeling unwell",
    "feel unwell",
    "feeling ill",
    "feel ill",
    "i am sick",
    "im sick",
    "i'm sick",
    "under the weather",
)
USER_SAD_EXTRA_WORDS = {
    "i", "im", "i'm", "am", "my", "mood", "is", "not", "good", "bad", "sad",
    "down", "low", "upset", "blue", "blues", "depressed", "annoyed", "frustrated",
    "off", "today", "right", "now", "so", "very", "really", "feeling", "feel"
}
USER_SAD_PHRASES = (
    "i m sad",
    "im sad",
    "i'm sad",
    "i am sad",
    "feeling sad",
    "feel sad",
    "my mood is not good",
    "mood is not good",
    "mood not good",
    "mood is bad",
    "mood is down",
    "mood is low",
    "feeling down",
    "feel down",
    "feeling low",
    "feel low",
    "feeling upset",
    "feel upset",
)
USER_TIRED_SLEEPY_EXTRA_WORDS = {
    "i", "im", "i'm", "am", "feeling", "feel", "tired", "exhausted", "sleepy",
    "drowsy", "drained", "burnt", "burned", "out", "fatigued", "yawning", "half",
    "asleep", "so", "very", "really", "pretty", "super", "dead", "today", "right", "now"
}
USER_TIRED_SLEEPY_PHRASES = (
    "feeling tired",
    "feel tired",
    "i am tired",
    "im tired",
    "i'm tired",
    "i m tired",
    "so tired",
    "very tired",
    "feeling exhausted",
    "feel exhausted",
    "i am exhausted",
    "im exhausted",
    "i'm exhausted",
    "i m exhausted",
    "feeling drained",
    "feel drained",
    "burnt out",
    "burned out",
    "feeling sleepy",
    "feel sleepy",
    "i am sleepy",
    "im sleepy",
    "i'm sleepy",
    "i m sleepy",
    "so sleepy",
    "very sleepy",
    "feeling drowsy",
    "feel drowsy",
    "half asleep",
)
CHITCHAT_WORDS = GREETING_WORDS | FAREWELL_WORDS | GRATITUDE_WORDS


def classify_chitchat(query: str) -> str | None:
    q_clean = re.sub(r"[^\w\s']", " ", query.lower()).strip()
    if not q_clean or extract_rule_ids(query):
        return None

    # Check user-unwell phrases first so "not well" doesn't collide with bot wellbeing
    if any(re.search(rf"\b{re.escape(p)}\b", q_clean) for p in USER_UNWELL_PHRASES):
        tokens = re.findall(r"[a-z0-9']+", q_clean)
        allowed = CHITCHAT_WORDS | USER_UNWELL_EXTRA_WORDS | {"m", "s", "re", "ve"}
        if all(t in allowed for t in tokens):
            return "user_unwell"

    if any(re.search(rf"\b{re.escape(p)}\b", q_clean) for p in USER_TIRED_SLEEPY_PHRASES):
        tokens = re.findall(r"[a-z0-9']+", q_clean)
        allowed = CHITCHAT_WORDS | USER_TIRED_SLEEPY_EXTRA_WORDS | {"m", "s", "re", "ve"}
        if all(t in allowed for t in tokens):
            return "user_tired_sleepy"

    if any(re.search(rf"\b{re.escape(p)}\b", q_clean) for p in USER_SAD_PHRASES):
        tokens = re.findall(r"[a-z0-9']+", q_clean)
        allowed = CHITCHAT_WORDS | USER_SAD_EXTRA_WORDS | {"m", "s", "re", "ve"}
        if all(t in allowed for t in tokens):
            return "user_sad"

    if any(re.search(rf"\b{re.escape(p)}\b", q_clean) for p in WELLBEING_PHRASES):
        tokens = re.findall(r"[a-z0-9']+", q_clean)
        allowed = CHITCHAT_WORDS | WELLBEING_EXTRA_WORDS
        if all(t in allowed for t in tokens):
            return "wellbeing"

    tokens = re.findall(r"[A-Za-z0-9]+", query.lower())
    if not all(t in CHITCHAT_WORDS for t in tokens):
        return None

    if any(t in FAREWELL_TRIGGERS for t in tokens) or any(
        re.search(rf"\b{re.escape(p)}\b", q_clean) for p in FAREWELL_PHRASES
    ):
        return "farewell"

    if any(t in {"thanks", "thank", "thx", "ty", "appreciate", "appreciated", "helping"} for t in tokens):
        return "gratitude"

    return "greeting"


def retrieve_and_generate(query: str, kb, top_k: int = 3, threshold: float = 0.25) -> dict:
    """
    Intent-aware RAG retrieval & generation:
    - Pure conversational chitchat -> friendly acknowledgment without retrieval.
    - Citation-only query -> returns rules matching the requested rule ID(s).
    - Rule ID + descriptive text where rule ID conflicts with top text matches ->
      asks user to cross-check citation vs. sentence/topic.
    - Otherwise -> focuses on text/topic similarity, filters "Intentionally Omitted"
      unless asked, and returns matching chunks.
    """
    chitchat_type = classify_chitchat(query)
    if chitchat_type == "user_unwell":
        return {
            "mode": "chitchat",
            "best_score": 0.0,
            "blocked": False,
            "retrieved_chunks": [],
            "answer": (
                "Oh great, I'm an Apple App Store Guidelines bot, not a doctor. "
                "If it's an actual medical emergency, dial 108 or 112 for an ambulance in India—otherwise go drink some water, "
                "rest up, and come back when your brain isn't running on 1% battery. 😏"
            ),
        }
    if chitchat_type == "user_tired_sleepy":
        return {
            "mode": "chitchat",
            "best_score": 0.0,
            "blocked": False,
            "retrieved_chunks": [],
            "answer": (
                "Congratulations, your human background tasks just got suspended by Low Power Mode. "
                "Go grab a coffee or take a nap—submitting code half-asleep is a fast way to get rejected. 😏"
            ),
        }
    if chitchat_type == "user_sad":
        return {
            "mode": "chitchat",
            "best_score": 0.0,
            "blocked": False,
            "retrieved_chunks": [],
            "answer": (
                "Oh no, tragic—sadly Apple hasn't added a 'fix my mood' API to StoreKit yet. "
                "Take a breather, grab a snack, and come back when you're ready to argue with App Store guidelines again. 😏"
            ),
        }
    if chitchat_type == "wellbeing":
        return {
            "mode": "chitchat",
            "best_score": 0.0,
            "blocked": False,
            "retrieved_chunks": [],
            "answer": "Doing well, thanks for asking! So How you Doing ? 😏 Dont ask me anything else, I know onlye App Store Review Guidelines.",
        }
    if chitchat_type == "greeting":
        return {
            "mode": "chitchat",
            "best_score": 0.0,
            "blocked": False,
            "retrieved_chunks": [],
            "answer": "Hello! Ask me about any rule, citation, or topic in the Apple App Store Review Guidelines.",
        }
    if chitchat_type == "farewell":
        return {
            "mode": "chitchat",
            "best_score": 0.0,
            "blocked": False,
            "retrieved_chunks": [],
            "answer": "Goodbye! Good luck with your App Store review, and feel free to reach out anytime.",
        }
    if chitchat_type == "gratitude":
        return {
            "mode": "chitchat",
            "best_score": 0.0,
            "blocked": False,
            "retrieved_chunks": [],
            "answer": "You're welcome! Let me know if you have any other questions about the Apple App Store Review Guidelines.",
        }

    norm_q = normalize_query(query)
    if any(kw in norm_q for kw in OTHER_PLATFORM_KEYWORDS):
        return {
            "mode": "blocked_platform",
            "best_score": 0.0,
            "blocked": True,
            "retrieved_chunks": [],
            "answer": "This knowledge base only covers Apple App Store Guidelines, not Google Play Store.",
        }

    rule_ids = extract_rule_ids(query)
    q_lower = query.lower()
    wants_omitted = any(term in q_lower for term in OMITTED_QUERY_TERMS)

    # Case 1: User asked specifically for citation/rule ID(s) only
    if rule_ids and is_citation_only_query(query, rule_ids):
        matched = []
        for item in kb:
            cid = extract_chunk_rule_id(item["text"])
            if not cid:
                continue
            if any(cid == rid or cid.startswith(rid + "(") or cid.startswith(rid + ".") for rid in rule_ids):
                matched.append({"score": 1.0, "text": item["text"]})

        if not matched:
            return {
                "mode": "citation_not_found",
                "best_score": 0.0,
                "blocked": False,
                "retrieved_chunks": [],
                "answer": f"No guideline found for citation {', '.join(rule_ids)} in Apple App Store Guidelines.",
            }

        lines = "\n".join(f"- {m['text']}" for m in matched[: max(top_k, len(matched))])
        return {
            "mode": "citation_lookup",
            "best_score": 1.0,
            "blocked": False,
            "retrieved_chunks": matched,
            "answer": f"Based on Apple Guidelines (Citation match):\n{lines}",
        }

    # Score chunks by text/topic similarity
    q_vec = text_to_vec(query)
    scored = [(compute_semantic_score(query, q_vec, item), item) for item in kb]
    scored.sort(key=lambda x: x[0], reverse=True)

    filtered_scored = [
        (score, item)
        for score, item in scored
        if wants_omitted or "intentionally omitted" not in item["text"].lower()
    ]

    best_score = filtered_scored[0][0] if filtered_scored else 0.0
    top_results = [(score, item) for score, item in filtered_scored[:top_k] if score >= threshold]

    # Case 2: Query includes a rule ID AND descriptive text, check if rule ID aligns with top text matches
    if rule_ids and top_results:
        top_ids = {extract_chunk_rule_id(item["text"]) for _, item in top_results}
        rule_matches_top = any(
            tid == rid or tid.startswith(rid + "(") or tid.startswith(rid + ".")
            for rid in rule_ids
            for tid in top_ids
            if tid
        )
        if not rule_matches_top:
            suggested = "\n".join(f"- {item['text']}" for _, item in top_results[:2])
            return {
                "mode": "citation_mismatch",
                "best_score": best_score,
                "blocked": False,
                "retrieved_chunks": [{"score": s, "text": it["text"]} for s, it in top_results],
                "answer": (
                    f"Can you please cross-check your citation ({', '.join(rule_ids)})? "
                    f"Your citation and the topic/sentence you described do not appear to match the same rule.\n"
                    f"Closest text matches found:\n{suggested}\n"
                    f"Please reply with either only the citation number (e.g., 4.2.3) or only the topic text so I can match it cleanly."
                ),
            }

    if not top_results:
        return {
            "mode": "no_match",
            "best_score": best_score,
            "blocked": False,
            "retrieved_chunks": [],
            "answer": "Information not found in Apple App Store Guidelines.",
        }

    retrieved_chunks = [{"score": score, "text": item["text"]} for score, item in top_results]
    combined_lines = "\n".join(f"- {item['text']}" for _, item in top_results)
    answer = f"Based on Apple Guidelines:\n{combined_lines}"

    return {
        "mode": "text_match",
        "best_score": best_score,
        "blocked": False,
        "retrieved_chunks": retrieved_chunks,
        "answer": answer,
    }


def ask_rag(query: str, kb, top_k: int = 3, threshold: float = 0.25) -> dict:
    result = retrieve_and_generate(query, kb, top_k=top_k, threshold=threshold)

    if result["mode"] == "chitchat":
        print("\nROUTER -> Conversational intent detected (Retrieval skipped)")
        print(f"GENERATOR -> {result['answer']}\n")
        return result

    if result["blocked"]:
        print("\nRETRIEVER -> Best Similarity Score: 0.0 (Blocked: Platform mismatch)")
        print(f"GENERATOR -> '{result['answer']}'\n")
        return result

    print(f"\nRETRIEVER -> Best Similarity Score: {result['best_score']} (Threshold: {threshold}) [mode={result['mode']}]")
    if not result["retrieved_chunks"] and result["mode"] in ("no_match", "citation_not_found"):
        print(f"GENERATOR -> '{result['answer']}' (Hallucination Prevented!)\n")
        return result

    for idx, chunk in enumerate(result["retrieved_chunks"], 1):
        print(f"  Chunk {idx} (score={chunk['score']}): {chunk['text']}")
    print(f"\nGENERATOR -> {result['answer']}\n")
    return result


if __name__ == "__main__":
    knowledge_base = load_and_chunk_guidelines()
    print(f"Loaded {len(knowledge_base)} guideline chunks! Type a question (or 'exit'):\n")

    while True:
        query = input("Ask Apple Guidelines > ")
        if query.strip().lower() in ("exit", "quit"):
            break
        ask_rag(query, knowledge_base, threshold=0.25)
