"""Content of the project pages. Run tools/build.py after editing.

Text fields are HTML. Claims come from each project's README, manifest or store
listing: when a project changes, update it here too.
"""

GH = "https://github.com/simfeo/"
PLAY = "https://play.google.com/store/apps/details?id="
NC = "PolyForm Noncommercial 1.0.0"
TEN_LANGUAGES = (
    "English, German, Spanish, French, Italian, Japanese, Korean, Portuguese, Ukrainian and Chinese"
)

PROJECTS = [
    {
        "slug": "7ui",
        "compatibility": "Android 10 or newer",
        "name": "7UI",
        "theme": "sevenui",
        "kind": "app",
        "category": "UtilitiesApplication",
        "os": "Android 10 or newer",
        "title": "7UI: free gesture launcher for Android, no ads",
        "description": "7UI is a free Android home screen launcher with gestures, paged apps, folders, widgets and a side panel. No ads, no tracking, no internet access.",
        "tagline": "A home screen launcher for people who like their phone tidy and fast to move around.",
        "button": ("Google Play", PLAY + "com.idimus.sevenui"),
        "repo": GH + "7UI",
        "icon": "icon-7ui.webp",
        "shots": [
            ("7ui-home.webp", 640, 1280, "7UI home screen with app icons, a search bar and a dock"),
            ("7ui-apps.webp", 640, 1280, "7UI apps screen showing a grid of installed apps"),
            ("7ui-quick.webp", 640, 1280, "Quick options menu after a long press on the Calendar icon"),
            ("7ui-settings.webp", 640, 1280, "7UI settings with grid size and gesture switches"),
        ],
        "about": [
            "7UI replaces the home screen on stock Android. Swipe up for your apps, swipe sideways through your pages, and long-press anything for quick actions.",
            "It is free in full: no ads, no purchases, no paid version. The app does not request internet access, so your layout cannot leave your phone.",
        ],
        "why_title": "Why 7UI exists",
        "why": [
            "Stock Android puts every app in one long scrolling list and gives a whole page to a news feed. 7UI takes the other route. Apps sit on pages you arrange yourself, so each one stays where your thumb expects it, and there is no feed at all.",
            "A launcher also sees every app you open. That is a good reason for it to have no internet access, no account and no analytics.",
        ],
        "features": [
            ("Home screen", [
                "Multiple pages on a 4x6 grid, a four-slot dock and an optional search bar",
                "Widgets you can move and resize, and folders in five colors",
                "A layout lock that prevents accidental changes",
            ]),
            ("Apps screen", [
                "Pages in a 4x5, 5x5 or 5x6 grid instead of one long list",
                "Sort by name, color, category or install date, then return to your own order at any time",
                "Live search, with Locate to show where an app sits",
            ]),
            ("Gestures", [
                "The apps screen follows your finger as you swipe up",
                "Swipe down for notifications",
                "Long-press an icon for shortcuts, app info and uninstall",
            ]),
            ("Side panel and backup", [
                "A slim handle on the screen edge opens your favorite apps from inside any app",
                "Save your layout and settings to a file and restore them later",
            ]),
        ],
        "fit": [
            "You want a paged app drawer you can arrange by hand",
            "You have a phone with stock Android, such as a Pixel",
            "You prefer apps that work without internet access",
        ],
        "misfit": [
            "You want a news feed next to your home screen",
            "Your phone runs Android 9 or older",
        ],
        "start_title": "How to install 7UI",
        "start": [
            "Install 7UI from Google Play, or download the APK from GitHub releases.",
            "Open Settings, then Apps, Default apps, Home app.",
            "Pick 7UI.",
        ],
        "faq": [
            ("Is 7UI really free?", "Yes. Every feature is included, with no ads, in-app purchases or subscriptions."),
            ("Does 7UI collect any data?", "No. It has no account, analytics or tracking, and it does not request internet access."),
            ("Can I move my layout to another phone?", "You can save your layout and settings to a file and restore them. Widgets have to be added again after a reinstall."),
            ("Is 7UI open source?", "The source code is public on GitHub under the PolyForm Noncommercial license. Personal and other noncommercial use is free; commercial use needs separate permission."),
        ],
        "facts": [("Platform", "Android 10 or newer"), ("Price", "Free, no ads"), ("Internet access", "None"), ("Languages", TEN_LANGUAGES), ("License", NC)],
    },
    {
        "slug": "sim-music",
        "compatibility": "Android 10 or newer",
        "name": "Sim Music",
        "theme": "music",
        "kind": "app",
        "category": "MultimediaApplication",
        "os": "Android 10 or newer",
        "title": "Sim Music: offline folder music player for Android",
        "description": "Sim Music is a free offline music player for Android that plays your music by folders. Playlists, widget and Android Auto, with no ads and no tracking.",
        "tagline": "A player for the songs already on your phone, built around the folders you keep them in.",
        "button": ("Google Play", PLAY + "com.idimus.simmusic"),
        "repo": GH + "SimMusic",
        "icon": "icon-simmusic.webp",
        "shots": [
            ("simmusic-folders.webp", 640, 1138, "Sim Music folder list with album art and paths"),
            ("simmusic-player.webp", 640, 1138, "Sim Music player screen with a track playing"),
            ("simmusic-albums.webp", 640, 1138, "Albums in the dark theme"),
            ("simmusic-widget.webp", 640, 1138, "Sim Music widget on a home screen"),
        ],
        "about": [
            "Sim Music plays the music files stored on your phone. Every folder that holds music appears in one list, and one tap plays the whole folder.",
            "It is free, has no ads and needs no account. It does not request internet access, so your library and listening habits stay on the phone.",
        ],
        "why_title": "Why play music by folder",
        "why": [
            "If you have collected music over the years, your folders are the real order: by artist, by mood, by the trip you made the mix for. Players that sort only by tags lose that order, especially when the tags are missing or wrong.",
            "Sim Music starts from the folders. Tracks, albums, artists and playlists are still there when you want them.",
        ],
        "features": [
            ("Folders", [
                "All music folders in one list, with path and album art",
                "An optional tree view, where playing a folder includes its subfolders",
                "Sort by name or by full path",
            ]),
            ("Library and search", [
                "Tracks, albums, artists and playlists within thumb reach",
                "A letter bar that follows the alphabet of your language",
                "Natural sorting, so Track 2 comes before Track 10",
            ]),
            ("Playlists", [
                "Finds the M3U, M3U8 and PLS files already on your phone",
                "Saves your playlists as plain M3U8 files that other players can read",
            ]),
            ("Player, widget and car", [
                "Seek bar, shuffle, repeat and queue, plus lock screen, Bluetooth and headset controls",
                "A resizable home screen widget",
                "Android Auto, with browsing, search and album art",
            ]),
        ],
        "fit": [
            "You own your music as files and keep it in folders",
            "You want a player with no ads, account or internet access",
            "You use playlists in M3U format",
        ],
        "misfit": [
            "You listen through a streaming service",
            "You need to edit PLS playlists, which Sim Music can only play",
        ],
        "start_title": "How to start with Sim Music",
        "start": [
            "Install Sim Music from Google Play, or download the APK from GitHub releases.",
            "Allow access to the music on your phone.",
            "Open Folders and press play next to any folder.",
        ],
        "faq": [
            ("Does Sim Music work offline?", "Yes, always. It plays files stored on the phone and does not request internet access."),
            ("Can it play a folder with all its subfolders?", "Yes. Turn on the tree view, then play the parent folder."),
            ("Does it support Android Auto?", "Yes. You can browse and search your library on the car screen, with album art."),
            ("Can other players use my playlists?", "Yes. Playlists you create are saved as plain M3U8 files in a folder you choose."),
        ],
        "facts": [("Platform", "Android 10 or newer"), ("Price", "Free, no ads"), ("Internet access", "None"), ("Playlists", "M3U, M3U8, PLS (play only)"), ("Languages", TEN_LANGUAGES), ("License", NC)],
    },
    {
        "slug": "7mixer",
        "compatibility": "Android 10 or newer",
        "name": "7Mixer",
        "theme": "mixer",
        "kind": "app",
        "category": "UtilitiesApplication",
        "os": "Android 10 or newer",
        "title": "7Mixer: per-app volume for Pixel and Android Auto",
        "description": "7Mixer gives Pixels and other Android phones a volume slider per app, without root. Turn music down and keep navigation loud, even in Android Auto.",
        "tagline": "Per-app volume for Android phones that have no mixer of their own, such as Pixels.",
        "button": ("Download APK", GH + "7Mixer/releases/latest"),
        "repo": GH + "7Mixer",
        "icon": "icon-7mixer.svg",
        "shots": [
            ("7mixer-phone.webp", 448, 1000, "7Mixer main screen with output profiles and app sliders"),
            ("7mixer-overlay.webp", 448, 1000, "A 7Mixer slider next to the system volume panel"),
        ],
        "wide": ("7mixer-car.webp", 770, 490, "7Mixer on an Android Auto screen with volume controls for YouTube Music and navigation voice"),
        "about": [
            "7Mixer gives every app that plays sound its own volume level. Turn YouTube Music, Spotify or the radio app down and leave Waze or Google Maps at full volume.",
            "It works without root, through the free Shizuku app. Sound is not rerouted or recorded, so there is no added delay and no quality loss.",
        ],
        "why_title": "The problem 7Mixer solves",
        "why": [
            "You are driving, the music is loud, and the navigation voice disappears under it. Some phones have a per-app mixer for this. Pixels and many others do not: one media slider controls everything.",
            "7Mixer adds the missing sliders, on the phone and on the car screen. Levels come back by themselves after a call, a reconnect or an app restart, so you set them once and drive.",
        ],
        "features": [
            ("Volume per app", [
                "A slider for every app that plays sound, with a switch to leave any app alone",
                "One permanent row for the navigation voice, so you can set it between prompts",
            ]),
            ("Profiles per output", [
                "Phone speaker, wired headphones, Bluetooth and Android Auto each keep their own levels",
                "7Mixer switches profiles by itself, and any profile can be turned off",
            ]),
            ("In the car", [
                "Shows up in the Android Auto app list",
                "Plus and minus buttons for each app on the car screen",
            ]),
            ("Quick access", [
                "Optional sliders next to the system volume panel",
                "A Quick Settings tile that opens the sliders over any app",
            ]),
        ],
        "fit": [
            "Your phone has no per-app volume and you use it for navigation",
            "You want different levels for the car, headphones and speaker",
            "You are comfortable installing an APK and setting up Shizuku once",
        ],
        "misfit": [
            "You need to make an app louder than the system volume, because levels can only go down",
            "You do not want an extra step after a reboot, because Shizuku has to be started again",
        ],
        "start_title": "How to set up 7Mixer",
        "start": [
            "Install Shizuku from Google Play and start it with Wireless debugging.",
            "Download the 7Mixer APK from GitHub releases and install it.",
            "Open 7Mixer, tap Allow, and choose Allow all the time in the Shizuku dialog.",
            "For the car, allow unknown sources in the Android Auto developer settings.",
        ],
        "start_note": f'Play Protect may block the install because of the volume-key feature. The <a href="{GH}7Mixer#install">setup guide on GitHub</a> covers that and the Android Auto steps in detail.',
        "faq": [
            ("Does 7Mixer need root?", "No. It uses Shizuku, which lets an app run code with the same rights as the adb shell."),
            ("Where can I download 7Mixer?", "From GitHub releases, as an APK. It is not on Google Play. The app tells you when a newer release is out."),
            ("Can 7Mixer make an app louder?", "No, it can only turn apps down. Keep the phone or car volume up and lower the louder apps."),
            ("Does it add audio delay?", "No. It uses the same Android mechanism that lowers music under navigation prompts, so the sound is never rerouted."),
        ],
        "facts": [("Platform", "Android 10 or newer"), ("Price", "Free"), ("Root", "Not needed"), ("Requires", "Shizuku, restarted after each reboot"), ("Android Auto", "Supported"), ("License", NC)],
    },
    {
        "slug": "horologium",
        "compatibility": "Android 9 or newer",
        "name": "Horologium",
        "theme": "horologium",
        "kind": "app",
        "category": "UtilitiesApplication",
        "os": "Android 9 or newer",
        "title": "Horologium: offline sunrise, sunset and Moon phase app",
        "description": "Horologium is a free offline Android app for sunrise, sunset, Moon phases, calendar and compass anywhere on Earth. No ads, no account, 24 languages.",
        "tagline": "Sun, Moon and calendar in one simple app that works fully offline.",
        "button": ("Google Play", PLAY + "sim.horologium.app"),
        "repo": GH + "Horologium",
        "icon": "icon-horologium.webp",
        "shots": [
            ("horologium-sun.webp", 640, 1138, "Sunrise, sunset and day length for London"),
            ("horologium-compass.webp", 640, 1138, "Compass with azimuth and air pressure"),
            ("horologium-zodiac.webp", 640, 1138, "Zodiac signs with their date ranges"),
        ],
        "about": [
            "Horologium shows when the sun rises and sets, what the Moon is doing and where you are in the year. It calculates everything on the phone, for any place on Earth.",
            "There are no ads, no account and no internet connection involved.",
        ],
        "why_title": "Why it works offline",
        "why": [
            "Sunrise and sunset matter most where there is no signal: on a trail, at a campsite, on a beach waiting for the light. An app that has to ask a server is no use there.",
            "The sun and the Moon follow known math, so Horologium only needs your coordinates. Type them in, or fill them in once from GPS.",
        ],
        "features": [
            ("Sun", [
                "Sunrise, sunset and day length for any coordinates",
                "Daylight saving time rules for the EU and for the US and Canada",
            ]),
            ("Moon", [
                "Phase, illumination, age, distance and constellation",
                "Dates of the next full Moon and new Moon",
            ]),
            ("Calendar and zodiac", [
                "Month view with ISO week numbers, the day of the year and the days left",
                "Zodiac signs with their date ranges, and the Chinese zodiac years",
            ]),
            ("Compass and barometer", [
                "Azimuth and air pressure, on devices that have these sensors",
            ]),
        ],
        "fit": [
            "You hike, travel or photograph and want to know when the light changes",
            "You often have no signal",
            "You want Moon phases without ads around them",
        ],
        "misfit": [
            "You need a weather forecast",
            "You need a compass on a device without a compass sensor",
        ],
        "start_title": "How to start with Horologium",
        "start": [
            "Install Horologium from Google Play.",
            "Enter your coordinates, or fill them in from GPS.",
            "Swipe between Sun, Moon, calendar, zodiac and compass.",
        ],
        "faq": [
            ("Does Horologium need the internet?", "No. All times and phases are calculated on the phone."),
            ("Can I check another city?", "Yes. Enter the coordinates of any place on Earth."),
            ("Why does it ask for location?", "Only to fill in your coordinates from GPS. You can type them in by hand instead."),
            ("Is Horologium open source?", "Yes, under the GNU General Public License v3.0."),
        ],
        "facts": [("Platform", "Android 9 or newer, phones and tablets"), ("Price", "Free, no ads"), ("Internet access", "Not needed"), ("Languages", "24"), ("License", "GPL-3.0")],
    },
    {
        "slug": "coolreader",
        "compatibility": "Android 5 or newer",
        "name": "CoolReader",
        "theme": "reader",
        "kind": "app",
        "category": "BookApplication",
        "os": "Android 5 or newer",
        "title": "CoolReader APK for modern Android: EPUB and FB2 reader",
        "description": "An unofficial CoolReader build that works on current Android. Books are visible again on Android 11 and later, sorting is fixed, and the APK is free.",
        "tagline": "The classic open source e-book reader, rebuilt so it works on current Android.",
        "button": ("Download APK", GH + "coolreader/releases/latest"),
        "repo": GH + "coolreader",
        "icon": "icon-coolreader.webp",
        "icon_class": "bare",
        "shots": [
            ("coolreader-library.webp", 640, 1280, "Book list with authors, titles and covers"),
            ("coolreader-page.webp", 640, 1280, "A page of Alice's Adventures in Wonderland"),
        ],
        "about": [
            "CoolReader is an open source e-book reader by Vadim Lopatin. This is an unofficial fork that rebuilds it for current Android versions and fixes what newer systems broke.",
            "It opens EPUB, FB2, FB3, MOBI, DOCX, RTF, ODT, CHM, HTML and plain text files.",
        ],
        "why_title": "Why this fork exists",
        "why": [
            "CoolReader is no longer on Google Play, and Android kept changing. From Android 11 the system hides EPUB and FB2 files from apps that use the old storage permission, so an old build shows an empty library.",
            "This fork updates the app instead of replacing it. It keeps the reader people already know and repairs storage access, sorting and the screen layout.",
        ],
        "features": [
            ("Fixed for new Android", [
                "Books are visible again on Android 11 and later",
                "No empty white bar at the top of the screen",
                "Text no longer slides under the status bar and navigation buttons on Android 15 and later",
            ]),
            ("Better file browser", [
                "Sort by file name, author, title or date, and the choice is remembered",
                "File dates are shown correctly",
            ]),
            ("Updated inside", [
                "Targets Android 16",
                "Current versions of the font and text libraries, including FreeType and HarfBuzz",
            ]),
        ],
        "fit": [
            "You used CoolReader before and want it back on a new phone",
            "Your library is in EPUB or FB2 files",
            "You prefer an open source reader",
        ],
        "misfit": [
            "You want updates through Google Play",
            "Your books are protected by a store's DRM",
        ],
        "start_title": "How to install this CoolReader build",
        "start": [
            "If you have the old Play Store version, back up the <code>/sdcard/.cr3</code> folder to keep your settings, then uninstall the app.",
            "Download the arm64-v8a APK, which suits almost every modern phone. The universal APK works everywhere.",
            "Open the app and turn on All files access when the system screen appears.",
        ],
        "faq": [
            ("Is this the official CoolReader?", "No. It is an unofficial fork. The original project is by Vadim Lopatin."),
            ("Why must I uninstall the old version first?", "This build is signed with a different key, so Android will not install it over the Play Store version."),
            ("Why does it need All files access?", "From Android 11 the older storage permission no longer covers e-book files. Without All files access, the system hides your books from the app."),
            ("Which APK should I choose?", "Choose arm64-v8a for a modern phone or tablet, armeabi-v7a for an older 32-bit device, and universal if you are not sure."),
        ],
        "facts": [("Platform", "Android 5 or newer"), ("Price", "Free"), ("Formats", "EPUB, FB2, FB3, MOBI, DOCX, RTF, ODT, CHM, HTML, TXT"), ("Original author", "Vadim Lopatin"), ("License", "GPL-2.0")],
    },
    {
        "slug": "phonesync",
        "compatibility": "Windows, and Android 10 or newer for the Wi-Fi app",
        "name": "PhoneSync",
        "theme": "sync",
        "kind": "app",
        "category": "UtilitiesApplication",
        "os": "Windows; Android 10 or newer for the companion app",
        "title": "PhoneSync: copy new Android photos to a Windows PC",
        "description": "PhoneSync copies only new photos and videos from an Android phone to dated folders on a Windows PC, over USB or Wi-Fi. No cloud, free for personal use.",
        "tagline": "Only the new photos, into a dated folder on your PC, over USB or Wi-Fi.",
        "button": ("Download", GH + "PhoneSync/releases/latest"),
        "repo": GH + "PhoneSync",
        "icon": "icon-phonesync.svg",
        "shots": [
            ("phonesync-phone.webp", 640, 1428, "PhoneSync on Android, connected to a PC and ready to sync"),
        ],
        "wide": ("phonesync-windows.webp", 1350, 856, "PhoneSync on Windows with a phone connected over Wi-Fi"),
        "about": [
            "PhoneSync compares the camera folder on your Android phone with the photo archive on your Windows PC and copies what is missing. Each sync goes into a folder named by date, and each phone has its own place in the archive.",
            "Files go straight from the phone to your computer. No cloud service is involved.",
        ],
        "why_title": "Why not just copy the folder?",
        "why": [
            "Copying by hand means remembering where you stopped last time. Copy too much and you get duplicates; copy too little and you lose photos. Sync tools often bring back the pictures you deleted on purpose.",
            "PhoneSync works in the spirit of the old Windows Mobile ActiveSync: connect, see how many files are new, press one button. Photos you removed from the archive stay removed.",
        ],
        "features": [
            ("Knows what is new", [
                "A file is new only if its name is nowhere in that phone's archive",
                "A date cutoff keeps deleted photos from coming back, and you can turn it off",
            ]),
            ("USB or Wi-Fi", [
                "Plug in a phone and PhoneSync scans it automatically",
                "The Android companion app syncs over Wi-Fi after a one-time pairing code",
                "It also works over a VPN into your home network",
            ]),
            ("Quiet by default", [
                "Nothing runs in the background unless you ask for it",
                "Optional automatic sync about every 15 minutes, on Wi-Fi only",
            ]),
            ("Command line", [
                "Dry runs, a chosen device and a chosen folder date, ready for scripts",
            ]),
        ],
        "fit": [
            "You keep a photo archive on a Windows PC",
            "You have several phones and want them kept apart",
            "You do not want your photos in a cloud",
        ],
        "misfit": [
            "Your computer runs macOS or Linux",
            "You use an iPhone",
            "You want two-way sync, because PhoneSync only copies from phone to PC",
        ],
        "start_title": "How to sync your phone",
        "start": [
            "Install PhoneSync on Windows from GitHub releases.",
            "Connect the phone over USB and press Sync now.",
            "For Wi-Fi, install the Android companion app, choose Pair a new phone on the PC and enter the code.",
        ],
        "code": ("PhoneSync --list\nPhoneSync --dry-run\nPhoneSync --device S22 --yesterday", "The same sync from the command line"),
        "faq": [
            ("Does PhoneSync upload photos to a cloud?", "No. Files go directly from the phone to your PC over USB or your own network."),
            ("Will it copy photos I already deleted from the archive?", "Not by default. Files older than the newest archived photo, minus one day, are skipped. You can include older files when you want them."),
            ("Do I need the Android app?", "Only for Wi-Fi. USB sync needs just the Windows program."),
            ("Can I use it with more than one phone?", "Yes. Each phone gets its own folder in the archive."),
        ],
        "facts": [("Platform", "Windows, plus an Android 10+ companion app"), ("Price", "Free for noncommercial use"), ("Connection", "USB (MTP) or Wi-Fi"), ("Cloud", "None"), ("Languages", TEN_LANGUAGES), ("License", NC)],
    },
    {
        "slug": "mobile-photo-viewer",
        "compatibility": "Windows, macOS and Linux",
        "name": "MobilePhotoViewer",
        "theme": "viewer",
        "kind": "app",
        "category": "MultimediaApplication",
        "os": "Windows, macOS, Linux",
        "title": "MobilePhotoViewer: motion photo and HEIC viewer for PC",
        "description": "View motion photos, HEIC files and 360 degree panoramas from your phone on Windows, macOS and Linux. Play the hidden video clip or save it as a file.",
        "tagline": "See on your computer what your phone really saved: motion photos, HEIC and 360&deg; panoramas.",
        "button": ("Download", GH + "MobilePhotoViewer/releases/latest"),
        "repo": GH + "MobilePhotoViewer",
        "icon": "icon-photoviewer.webp",
        "icon_class": "white",
        "wide": ("photoviewer-photo.webp", 1600, 910, "A photo opened in MobilePhotoViewer next to the folder tree"),
        "about": [
            "MobilePhotoViewer is a desktop photo browser with a folder tree, thumbnails and a metadata panel. On top of that, it understands the special formats phones produce.",
            "It plays the video clip inside a motion photo, opens HEIC files and shows 360&deg; panoramas as a sphere you can look around in.",
        ],
        "why_title": "The problem with phone photos on a PC",
        "why": [
            "Modern phones save more than a picture. A motion photo carries a short video inside the same file, and a photosphere is a whole scene. Copy them to a computer and many viewers show only a flat still, so the clip is there but you never see it.",
            "MobilePhotoViewer opens those files the way the phone does, and lets you save the clip as a normal video.",
        ],
        "features": [
            ("Motion photos", [
                "Plays Google and Samsung motion photos in JPEG and HEIC",
                "Save Video As exports the embedded clip",
            ]),
            ("Panoramas and large files", [
                "One click turns a 360&deg; photo into an interactive sphere",
                "Opens very large stills, such as 108-megapixel photos",
            ]),
            ("Browsing", [
                "Folder tree, adjustable thumbnails, preview and EXIF panel",
                "Sort by name, date, size or extension",
            ]),
            ("File management", [
                "Multi-select, cut, copy, paste, rename and delete to the recycle bin",
                "Drag pictures out into a folder or a chat app",
            ]),
        ],
        "fit": [
            "You copy phone photos to a computer",
            "You want to see or extract the video inside motion photos",
            "You need one viewer for Windows, macOS and Linux",
        ],
        "misfit": [
            "You want to edit or retouch photos",
            "You want a cloud gallery with albums and sharing",
        ],
        "start_title": "How to open a motion photo on a PC",
        "start": [
            "Download the installer for Windows, the DMG for macOS or the DEB package for Linux.",
            "Open the folder that holds your phone photos.",
            "Open a motion photo and press the play button or the space bar.",
            "To keep the clip, choose Save Video As.",
        ],
        "faq": [
            ("What is a motion photo?", "A still picture with a short video stored inside the same file. Google and Samsung phones produce them."),
            ("How do I extract the video from a motion photo?", "Open the photo in MobilePhotoViewer and choose Save Video As, or press Ctrl+S."),
            ("Can it open HEIC on Windows?", "Yes. The HEIC decoder is built in, so there is no codec to install."),
            ("Which image formats does it support?", "JPEG, PNG, WebP, BMP, GIF, TIFF, HEIC and HEIF, plus motion photos and 360&deg; panoramas."),
        ],
        "facts": [("Platform", "Windows, macOS and Linux"), ("Price", "Free for noncommercial use"), ("Formats", "JPEG, HEIC, HEIF, PNG, WebP, BMP, GIF, TIFF"), ("Built with", "C++17 and Qt 6"), ("License", NC)],
    },
    {
        "slug": "hardware-monitor-cpp",
        "compatibility": "C++17 on Windows, macOS and Linux",
        "name": "HardwareMonitorCpp",
        "theme": "hw",
        "kind": "code",
        "language": "C++17",
        "title": "HardwareMonitorCpp: C++ hardware monitoring library",
        "description": "A C++17 library for CPU, GPU, RAM, disk, network and battery sensors on Windows, macOS and Linux. No third-party dependencies, flat data model.",
        "tagline": "Every sensor on the machine as one flat list of readings.",
        "button": ("GitHub", GH + "HardwareMonitorCpp"),
        "repo": GH + "HardwareMonitorCpp",
        "tile": ("hw", "t-hw"),
        "wide": ("hardwaremonitor.webp", 1400, 642, "Terminal monitor listing CPU, GPU, memory, disk and network readings"),
        "wide2": ("hardwaremonitor-web.webp", 1400, 602, "Web dashboard with cards for CPU, GPU, memory, disks and network"),
        "about": [
            "HardwareMonitorCpp reads temperatures, clocks, load, power, memory, storage, network and battery data on Windows, macOS and Linux. It is a C++17 library with a small core and no third-party dependencies.",
            "Two finished applications come with it: a live terminal monitor and a web dashboard served by Python.",
        ],
        "why_title": "Why another monitoring library",
        "why": [
            "Most monitoring libraries return a tree: machine, CPU, core, sensor. You have to walk it, and your code has to know every kind of device.",
            "Here, one poll returns a flat array of readings. Asking for every temperature on the machine is a single filter call, and the whole snapshot turns into JSON without a custom visitor.",
        ],
        "features": [
            ("Simple to embed", [
                "Needs only the C++ standard library and the system's own APIs",
                "NVIDIA and PawnIO support is loaded at run time if present, never required to build",
                "Usable from Python or any language with a C interface",
            ]),
            ("Broad coverage", [
                "Intel and AMD processors, and Apple Silicon",
                "NVIDIA, Intel and AMD graphics",
                "Memory, drives, network interfaces, batteries and UPS units",
            ]),
            ("Mostly without admin rights", [
                "Load, clock, memory, network, storage, GPU and battery read as a normal user",
                "CPU temperature and power on Windows and some macOS sensors need elevated rights",
            ]),
        ],
        "fit": [
            "You are adding system monitoring to a C++ program",
            "You need the same code on Windows, macOS and Linux",
            "You want a ready terminal or web monitor",
        ],
        "misfit": [
            "You need fan or clock control, because the library only reads",
            "You need verified AMD Radeon or Intel Arc support: it is written but not yet tested on that hardware",
        ],
        "start_title": "Read every temperature in a few lines",
        "code": (
            """Monitor m;
m.addPlatformSources();
m.open();
m.poll();                  // prime load and throughput
Snapshot s = m.poll();

for (const Reading&amp; r : s.forQuantity(Quantity::Temperature))
    std::printf("%s %.1f %s\\n", r.channel.c_str(), r.value, unitSymbol(r.unit));""",
            "C++ example",
        ),
        "start": [
            "Clone the repository with its submodules.",
            "Run <code>python build_lib.py</code> for the library, <code>build_console.py</code> for the terminal monitor or <code>build_server.py</code> for the dashboard. They need only Python 3 and CMake.",
        ],
        "faq": [
            ("Which platforms are supported?", "Windows, macOS on Apple Silicon, and Linux."),
            ("Does it need administrator rights?", "Not for load, clocks, memory, network, storage, GPU or battery. On Windows, CPU temperature and package power need administrator rights and the PawnIO driver."),
            ("Can I use it from Python?", "Yes. The included web dashboard does exactly that, through a small C library and ctypes."),
            ("Can I use it in a commercial product?", "Yes, with a paid commercial license. Noncommercial use is free under PolyForm Noncommercial 1.0.0."),
        ],
        "facts": [("Language", "C++17, CMake 3.15 or newer"), ("Platforms", "Windows, macOS, Linux"), ("Dependencies", "None"), ("License", NC + ", or a commercial license")],
    },
    {
        "slug": "cpp-playground",
        "compatibility": "Chrome 95, Firefox 131, Safari 18.4 or newer",
        "name": "C++ Playground",
        "theme": "cpp",
        "kind": "web",
        "category": "DeveloperApplication",
        "os": "Any modern desktop browser",
        "title": "C++ Playground: Clang compiler running in your browser",
        "description": "A self-hosted C++ playground where Clang runs entirely in the browser through WebAssembly. Threads, exceptions and a debugger, with no server compiler.",
        "tagline": "A complete C++ toolchain that compiles, links and runs your code inside the browser.",
        "button": ("Try it", "https://cpp-playground-self-hosted.vercel.app"),
        "repo": GH + "CppPlaygroundSelfHosted",
        "icon": "icon-playground.svg",
        "wide": ("playground.webp", 1600, 826, "C++ Playground with a multi-file project, the editor and the compiler output"),
        "wide2": ("playground-errors.webp", 1400, 723, "Clang error messages shown in the playground"),
        "about": [
            "C++ Playground is an online C++ compiler without the server part. Clang, the linker and the standard library are themselves WebAssembly programs, so your code is compiled, linked and run on your own computer.",
            "It supports multi-file projects, C++11 to C++26, threads, exceptions and interactive input. After the page has loaded, it keeps working offline.",
        ],
        "why_title": "Why compile in the browser",
        "why": [
            "Online compilers usually send your code to a server. Someone has to run and secure that server, and your source leaves your machine.",
            "Here the server only hands over static files. Your code stays in the browser, there are no accounts, and hosting your own copy takes one Python command.",
        ],
        "features": [
            ("Real toolchain", [
                "Clang 23 with the full libc++ standard library",
                "Standards from C++11 to C++26 and optimization levels up to -O3",
                "Clang's own colored error messages",
            ]),
            ("Real programs", [
                "std::thread on web workers with shared memory",
                "Working exceptions, command line arguments and interactive std::cin",
            ]),
            ("Debugging", [
                "Breakpoints, stepping, a call stack and local variables, all in the page",
                "Crash backtraces with file and line in Chrome and Edge",
            ]),
            ("Yours to keep", [
                "Download a project as a ZIP with a working CMakeLists.txt",
                "Host it on any static web server",
            ]),
        ],
        "fit": [
            "You teach or learn C++ and want nothing to install",
            "You want a private compiler page on your own network",
            "You want to test a snippet without sending it to a server",
        ],
        "misfit": [
            "Your program needs networking",
            "You cannot spare a first download of about 35 MB",
        ],
        "start_title": "Host your own copy",
        "code": ("git clone https://github.com/simfeo/CppPlaygroundSelfHosted\ncd CppPlaygroundSelfHosted\npython serve.py", "Then open http://localhost:8080"),
        "start": [
            "You need Python 3 and nothing else. The compiler is already in the repository.",
            "To publish it, copy the <code>dist</code> folder to a static web server that sends the COOP and COEP headers.",
        ],
        "faq": [
            ("Is my code sent to a server?", "No. Compiling, linking and running all happen in your browser."),
            ("Does it work offline?", "Yes, once the page and the toolchain have loaded."),
            ("Which C++ standards are supported?", "C++11, 14, 17, 20, 23 and 26."),
            ("Which browsers work?", "Exceptions need Chrome 95, Firefox 131 or Safari 18.4, or newer. Crash backtraces work in Chrome and Edge."),
        ],
        "facts": [("Compiler", "Clang 23, libc++"), ("Runs on", "Any modern browser"), ("Self-hosting", "Python 3 or any static server"), ("License", "MIT")],
    },
    {
        "slug": "fancy-argument-parser",
        "compatibility": "C++11 or newer on Windows, macOS and Linux",
        "name": "FancyArgumentParser",
        "theme": "arg",
        "kind": "code",
        "language": "C++11 to C++23",
        "title": "FancyArgumentParser: single-header C++ argument parser",
        "description": "A single-header C++ command-line argument parser in the style of Python argparse. Typed values, validation, auto-generated help, C++11 to C++23, MIT.",
        "tagline": "Python's argparse, at home in a single C++ header.",
        "button": ("GitHub", GH + "FancyArgumentParser"),
        "repo": GH + "FancyArgumentParser",
        "tile": ("--", "t-arg"),
        "about": [
            "FancyArgumentParser handles command-line options for C++ programs. You describe the arguments, and it parses, converts and checks them, then writes the help text for you.",
            "It is one header with no dependencies, under the MIT license. PhoneSync uses it for its command line.",
        ],
        "why_title": "Why use it",
        "why": [
            "Python programmers get argument parsing for free. In C++ the choice is often between reading argv by hand and adding a library that brings its own build steps.",
            "FancyArgumentParser keeps the familiar argparse style and the simplest possible installation: copy one file into your project.",
        ],
        "features": [
            ("Arguments your way", [
                "Named and positional arguments in any order",
                "Python-style counts: ?, * and +",
                "Keyword-style declarations in C++20",
            ]),
            ("Checked values", [
                "int, long long, double, bool and string, plus vectors of them",
                "Choices, numeric ranges, file checks and your own validators",
                "Values written straight into your variables with BindTo",
            ]),
            ("Easy to adopt", [
                "No submodule, package or linking step",
                "Optional C++20 module",
                "Tested on Linux, macOS and Windows",
            ]),
        ],
        "fit": [
            "You are writing a command-line tool in C++",
            "You know argparse and want the same ideas",
            "You want to add one file, not a dependency",
        ],
        "misfit": [
            "Your compiler is older than C++11",
        ],
        "start_title": "A working example",
        "code": (
            """#include &lt;iostream&gt;
#include "argparse.h"

int main(int argc, char** argv)
{
    int count = 1;
    std::string name;

    auto parser = argparse::ArgumentParser("greet");
    parser.AddArgument(argparse::CreateNamedArgument("n", "name", 1).BindTo(&amp;name));
    parser.AddArgument(argparse::CreateNamedArgument("c", "count", 1)
        .BindTo(&amp;count).SetRequired(false));

    auto result = parser.ParseArgs(argc, argv);
    if (!result.IsArgValid())
    {
        std::cout &lt;&lt; result.GetErrorString() &lt;&lt; parser.GetHelp(80);
        return 1;
    }
}""",
            "C++ example",
        ),
        "start": [
            "Copy <code>argparse.h</code> into your project and include it.",
            f'Read the <a href="{GH}FancyArgumentParser/wiki/Tutorial">tutorial</a> and the <a href="{GH}FancyArgumentParser/wiki/Examples">examples</a>.',
        ],
        "faq": [
            ("Is it header-only?", "Yes. Everything is in argparse.h."),
            ("Which C++ versions does it support?", "C++11 and newer. It is tested continuously on C++17, C++20 and C++23."),
            ("Are arguments required by default?", "Yes. Call SetRequired(false) to make one optional."),
            ("Can I use it in commercial software?", "Yes. It is under the MIT license."),
        ],
        "facts": [("Language", "C++11 to C++23"), ("Dependencies", "None"), ("Install", "Copy one header"), ("License", "MIT")],
    },
]
