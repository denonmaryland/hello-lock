<div align="center">

<img src="docs/wordmark.svg" alt="Hello Lock" width="600">

<p><strong>Your name and logo on the lock screen, a power-down when you lock, and one of eleven power-on animations with a greeting every time you unlock.</strong><br>
Built on Omarchy's own lock service, with the password path left untouched.</p>

<p>
<a href="https://omarchyplugins.com/"><img alt="Omarchy plugin" src="https://img.shields.io/badge/omarchy-plugin-7AA2F7?style=flat-square"></a>
<img alt="PAM unchanged" src="https://img.shields.io/badge/password%20path-Omarchy's%2C%20unchanged-1E2330?style=flat-square">
<img alt="11 unlocks" src="https://img.shields.io/badge/unlocks-11%20animations-1E2330?style=flat-square">
<img alt="8 typing effects" src="https://img.shields.io/badge/typing-8%20effects-1E2330?style=flat-square">
<a href="LICENSE"><img alt="MIT" src="https://img.shields.io/badge/license-MIT-1E2330?style=flat-square"></a>
</p>

<img src="docs/charge.gif" alt="Typing a password charges the logo cell by cell; a wrong one scatters it" width="880">
<br><br>
<img src="docs/unlock-pixels.gif" alt="The pixels unlock: the symbol's pixels rain in and lock into place" width="420">

</div>

<br>

<table align="center">
<tr>
<td align="center" width="33%"><h3>Lock</h3>The screen collapses like an old CRT turning off. With several monitors it ripples across them. Your name, logo, clock and date wait on the other side, in your theme's colours.</td>
<td align="center" width="33%"><h3>Type</h3>The logo reacts to every character, your choice of eight ways. A wrong password is handled calmly: a short shake, <code>ACCESS DENIED · ATTEMPT 2</code>, and a hint from the third try.</td>
<td align="center" width="33%"><h3>Unlock</h3>One of eleven power-on animations, shuffled so you see them all, with a typed status line and a greeting. Your logo hands over to your unlock symbol in one of fifteen transitions.</td>
</tr>
</table>

<br>

## What you get

<table>
<tr>
<td width="50%" valign="top"><strong>Your name and logo.</strong><br>Type a wordmark and pick one of eleven styles drawn live, bring an SVG or PNG, or keep the Omarchy logo. Everything tints to your theme.</td>
<td width="50%" valign="top"><strong>Several looks, one click apart.</strong><br>Save a logo with its unlock symbol as a brand preset, switch between presets, or let Hello Lock cycle or shuffle them each time you lock.</td>
</tr>
<tr>
<td width="50%" valign="top"><strong>Forty unlock symbols, or your own.</strong><br>A console insignia family drawn for Hello Lock in five rows (System, Security, Signal, Space, Rank), the Omarchy symbol, your logo, or any image. The pixels unlock works for all of them.</td>
<td width="50%" valign="top"><strong>Little touches.</strong><br>Battery and weather after unlocking, holiday and birthday greetings, a "you were away 2h 14m" line, six restrained synth typing sounds, and a rare gold <em>legendary</em> unlock.</td>
</tr>
<tr>
<td width="50%" valign="top"><strong>Calm when you want it.</strong><br>Turn the greeting text, the blurred backdrop or both off, and the symbol animates straight over your desktop. Turn Hyprland's animations off and Hello Lock switches to gentle fades too.</td>
<td width="50%" valign="top"><strong>Safe by design.</strong><br>Password and fingerprint checks use PAM. Unlock visuals begin only after authentication succeeds, with an independent release gate. Weather is the only thing that goes online, and it is one switch away from off.</td>
</tr>
</table>

<div align="center">
<img src="docs/typing-effects.gif" alt="All eight typing effects, mid-typing: cells, scanline, liquid, decrypt, equalizer, sweep, pulse, off" width="880">
<br><br>
<img src="docs/onboarding.gif" alt="The setup screen: typing a wordmark, trying styles, picking an unlock symbol" width="720">
</div>

## Standalone technical preview

**[Download standalone technical preview 1](https://github.com/denonmaryland/hello-lock/releases/tag/standalone-preview-1)** ·
[Setup and removal](docs/standalone.md) · [Tested configurations](docs/support.md)

[![Watch the standalone preview demo](docs/standalone-demo.png)](docs/standalone-demo.mp4)

A 45-second visual demo: Omarchy first, then the standalone Studio and custom
wordmarks, images, symbols and presets. These are real visual previews;
authentication was tested separately in disposable VMs.

Settings and visual previews can now run independently of Omarchy from this
checkout: `./bin/hello-lock settings`. An experimental standalone password
locker now supports Hyprland and Sway, with explicit PAM setup and autonomous
VM authentication tests. Standalone locks now include persistent branding
rotation, optional sounds and status, weather with explicit opt-in, best-effort
CRT capture, automatic motion and opt-in idle/suspend integration. Local
[package builders](docs/packaging.md) support Arch/CachyOS, Fedora and Debian-family
formats; format availability alone does not establish runtime support. See [standalone setup and scope](docs/standalone.md).
The [autonomous distro test lab](docs/autonomous-testing.md) includes Arch,
Fedora, Ubuntu, Debian and CachyOS targets, with explicit verification status
for each. The baseline standalone suite passed on Arch/Hyprland, Fedora 44/Sway
and genuine CachyOS/Hyprland in disposable QXL/Mesa VMs, including real password
authentication and kernel-confirmed s2idle suspend. These are tested
configurations; inclusion in the matrix does not establish complete lock-screen
support. Expanded feature-test results and unresolved failures are recorded in
[standalone verification](docs/standalone.md#verification-and-remaining-work).
Deep S3 and physical hardware remain unverified.

The [standalone support policy](docs/support.md) lists the initial preview
configurations, installation paths and unverified distributions. The
[separate AI security review](docs/security-review-2026-11-03.md) records its
scope and limitations; it is not a human audit.

## Install

```bash
omarchy plugin add https://github.com/denonmaryland/hello-lock.git --enable
omarchy restart shell
```

After the restart, a short setup opens and asks five things: your name, your birthday, your logo, your unlock symbol and how it reacts as you type. You don't need to bring anything; without a config it uses your account's name and the Omarchy logo. Afterwards, open the settings from the Omarchy menu under **Appearance → Lock Screen** (**Style → Lock Screen** on Omarchy 4.0; the setup offers to add it) or with `omarchy-shell lock settings`.

Hello Lock replaces Omarchy's built-in lock screen; enabling it switches the stock one off. Your password checking is the same PAM code Omarchy uses. Lock services only load on a shell restart, hence the second command.

Try it without locking:

```bash
omarchy-shell lock preview                  # the lock screen (click to close)
omarchy-shell lock splashPreview            # a random unlock animation
omarchy-shell lock splashPreviewVariant 3   # a specific one: 0-10 (10 = pixels), 11 = legendary
omarchy-shell lock splashPreviewSymbol radar 10   # try a built-in symbol without changing your config
omarchy-shell lock previewTypingEffect liquid     # then: omarchy-shell lock preview, and type with
omarchy-shell lock previewType 6                  #   previewType N, previewSubmit, previewFailure
```

<details>
<summary><strong>Uninstall</strong></summary>
<br>

```bash
~/.config/omarchy/plugins/hello-lock/bin/hello-menu remove   # only if you added the menu entry
omarchy plugin remove hello-lock
omarchy restart shell
```

Omarchy's stock lock screen comes back. If you skip the first line, the **Appearance → Lock Screen** (Style on Omarchy 4.0) entry simply stops showing once Hello Lock is gone; you can delete its line from `~/.config/omarchy/extensions/omarchy-menu.jsonc` whenever you like.

</details>

<br>

# The details

## Setup

The first time the shell starts with Hello Lock, a short setup screen opens. It looks like the lock screen and asks five things:

1. **Your name**, prefilled from your account.
2. **Your birthday** (optional).
3. **Your logo:**
   - **Type it:** type a word and pick one of eleven styles, drawn live. **Omarchy** uses the very font the Omarchy logo is drawn from (letters only); the other ten use a pixel alphabet made for Hello Lock (letters and numbers).
   - **Use an image:** pick an SVG or PNG with the desktop file chooser. It's copied into `~/.config/hello-lock/`, so moving the original later is fine.
   - **Omarchy logo:** keep the default.
4. **Your unlock symbol**, the image that animates when you unlock:

   <img src="docs/symbols.png" alt="The 40 built-in unlock symbols, in rows: Omarchy, System, Security, Signal, Space, Rank" width="560">

   - **My logo / My name:** the logo from step 3 again. Wide wordmarks get extra room in the animation.
   - **Omarchy:** the Omarchy symbol.
   - **A console insignia:** 39 pixel symbols drawn for Hello Lock as one family, to match the unlock lines (SYSTEM ONLINE, UPLINK SECURED…). They come in five rows:
     - **System:** power, prompt, cursor, chip, bolt, gear, battery, core
     - **Security:** shield, key, lock, eye, crosshair, scan, visor, skull
     - **Signal:** radar, antenna, signal, wifi, satellite, waveform, link, infinity
     - **Space:** planet, moon, nova, sparkle, rocket, comet, ufo, alien
     - **Rank:** chevrons, insignia, medal, crown, star, gem, delta

5. **How it reacts as you type:** one of the [typing effects](#typing-effects), previewed live on your logo.

<p align="center"><img src="docs/onboarding.gif" alt="The setup screen: typing a wordmark, trying styles, picking an unlock symbol" width="620"></p>

The last step also offers to add **Lock Screen** to the Omarchy menu, under **Appearance** (**Style** on Omarchy 4.0), so you can come back to the settings without a terminal (it's ticked; untick it to leave your menu alone). Then **Save and try it** plays your unlock animation. Enter goes forward and Esc goes back. On the logo step, ↑/↓ switch options and Tab / Shift+Tab change the wordmark style. On the symbol step, ←/→ move along a row, ↑/↓ change rows, and the symbol's name shows below the grid. On the typing step, ←/→ or Tab pick the effect. Run the setup again any time, or use [Settings](#settings) to change one thing:

```bash
omarchy-shell lock onboarding
```

Wordmark previews stay in memory until Save. Imported images and saved wordmarks
use content-based filenames, so trying a new logo does not overwrite the one
your current settings use. Previous assets are retained, including when setup
is canceled. Saving backs up an existing `config.json` with a timestamp and
refuses to replace malformed or unreadable settings.

## Settings

Change anything later in one window, with no steps to click through. Open it from the Omarchy menu (**Super + Alt + Space**) under **Appearance → Lock Screen** (Style on Omarchy 4.0), or from a terminal:

```bash
omarchy-shell lock settings
```

<p align="center"><img src="docs/settings.png" alt="Settings Studio: an icon rail, unlock controls and a live symbol preview" width="720"></p>

An icon rail on the left holds eight sections: **You** (name, birthday, the status word), **Logo**, **Unlock** (symbol, the gold unlock, greeting, background and the transition), **Typing**, **Lock screen** (clock, power-down, motion, the menu entry), **Sound** (on/off, typing sound, volume, quiet hours), **Presets** (saved looks and rotation) and **Weather**. Each section's settings sit beside a **live preview** of what they change: the greeting as you type your name, your logo on a miniature lock screen, the unlock symbol and its transition (the real transition file, played in place), the real typing effect driven by pretend keystrokes, the CRT power-down as a storyboard, every sound cue with its waveform (**Play** runs the sound helper once per click), your presets as a carousel, and where the weather appears. The previews draw sample text only, make no network requests, and stop when hidden. The full-screen button and **Preview on the lock screen** still open the real previews. Each change saves as you make it and applies the next time you lock. The window keeps one timestamped backup of `config.json` per visit, and only the newest 10 backups are kept. Esc closes the window, and Ctrl+PageDown / Ctrl+PageUp move between sections. On screens smaller than the window it scales down to fit, and long sections scroll.

**Unlock timing:** Settings → Unlock has an **Unlock animation** switch. Turn it off to go straight to the desktop as soon as password or fingerprint authentication succeeds, with no visual handoff delay or splash. With animations on, **Automatic timing** keeps the existing sequences. Turn Automatic timing off for a **Maximum time on screen** slider and exact seconds entry (0.5–8.0 seconds). This caps the desktop overlay after the session has unlocked; it does not stretch a short sequence, speed up the artwork or delay authentication. Any key or click still dismisses it sooner. Explicit animation previews remain available while real unlock animations are off.

**Saved versus applied:** ordinary settings changes apply on the next lock and do not require a shell restart. Settings explicitly asks the service to reload successful saves, including preset changes, and reloads again when it closes. Branding stays fixed for a lock already in progress. After installing, enabling or updating the plugin, restart the shell once with `omarchy restart shell` so it loads the new service code. If a change appears to revert, check the visible save status first, close and reopen Settings, then run `~/.config/omarchy/plugins/hello-lock/bin/hello-lock-doctor` for read-only installation/configuration diagnostics. A failed save stays visible; restarting is not a substitute for fixing a write error.

A symbol you set by hand in `config.json` (a file path or `symbolParts`) shows as **Custom**. If you try a built-in symbol, you can switch back to Custom until you close the window.

**Appearance → Lock Screen** (Style on Omarchy 4.0) is added by the setup if you leave its box ticked, and **Settings → Lock screen → Show in the Omarchy menu** turns it on or off any time. It is one line in your own `~/.config/omarchy/extensions/omarchy-menu.jsonc`: Hello Lock keeps everything else in that file, saves a private (owner-only) backup before each change, and leaves the file alone if it can't read it or if you already have your own Lock Screen entry in that section. The line hides itself when Hello Lock isn't installed.

Omarchy 4.5 renamed the menu's Style section to Appearance. Hello Lock reads the section name from the installed Omarchy's own menu (`$OMARCHY_PATH/default/omarchy/omarchy-menu.jsonc`) and writes `appearance.lockscreen` or `style.lockscreen` to match. An entry Hello Lock added before you updated still counts as on: when the service loads it renames only that entry's key (with a backup, and only when the installed section is known and free), so it shows up under Appearance again. From a terminal: `bin/hello-menu status`, `add`, `remove` or `migrate` in the plugin folder; `bin/hello-menu section` prints the section name; `bin/hello-menu secure` only makes existing backups private.

## Brand presets

<p align="center"><img src="docs/presets.png" alt="The Presets section: three saved looks, a live carousel and Cycle presets selected" width="720"></p>

Open `omarchy-shell lock settings` and select **Presets**. Set your brand text in
**You**, choose a logo in **Logo** and a symbol in **Unlock**, then give the
combination a name and choose **Save new**. Names such as “Company / Primary” and
“Company / Alternate” keep multiple versions easy to identify.

- **Use** restores a saved combination; **Use next** advances in saved order.
- **Update selected** replaces that preset with your current branding and name.
  Editing branding does not change the saved preset until you update it.
- **Delete selected** asks for confirmation and leaves current branding intact.
- **On each lock** chooses current branding, cycling in saved order, or shuffling
  without an immediate repeat when at least two presets exist. All saved presets
  participate. A single preset stays fixed; an empty collection uses current branding.

Presets include brand text, logo/wordmark, tint and the unlock symbol (including
two-part custom symbols). Name, birthday, typing effect, motion, sound and weather
remain independent. Preset images are copied into Hello Lock’s private config
folder, so moving the original image does not break a saved preset. Deleting a
preset retains image files for other presets and config backups.

Rotation chooses once per lock and keeps the branding through unlock. Previews
and repeated lock requests do not advance it. The rotation position is kept in
memory; after a shell restart, cycling resumes after the manually selected preset.
Using a preset, changing rotation mode or changing the collection resets that
starting point. Presets live in `~/.config/hello-lock/config.json` as
`brandingPresets`, `selectedPreset` and `presetMode`; normal config backups cover them.

For scripting: `bin/hello-config preset create "Company / Primary"`,
`preset update "New name"`, `preset apply ID`, `preset next ""`,
`preset delete ID`, and `preset mode manual|cycle|shuffle`. Each successful command
prints the updated config. Settings waits for pending edits and image/wordmark work
before running a preset operation.

If you edit `config.json` by hand and a preset entry is malformed, Hello Lock skips it on the lock screen and in Settings without touching your other settings, and the preset commands refuse to save until it is fixed.

<details>
<summary><strong>Every setting in config.json</strong></summary>
<br>

Create `~/.config/hello-lock/config.json`. Every field is optional, and changes apply on the next lock:

```json
{
  "name": "Ada",
  "logo": "~/Pictures/my-logo.svg",
  "birthday": "12-10"
}
```

| Field | Default | What it does |
|---|---|---|
| `name` | your account's full name, else your username | Used in the greetings. |
| `brand` | `""` (shows `SYSTEM`) | Word for the first status line, e.g. `"ADA"` → `ADA ONLINE`. |
| `logo` | the Omarchy logo | SVG or PNG on the lock screen. Any shape works. |
| `symbol` | your `logo` | The image that animates on unlock: a path, a built-in by name, like `"@omarchy"` or `"@bolt"` (every name is in `symbols/`), or `"@shuffle"` for a different built-in every unlock (each one before any repeats; Settings → Unlock → **Shuffle**). |
| `wordmarkText` | `""` | Set by setup when you type a wordmark; Save generates `wordmark-<hash>.svg` and updates `logo`. |
| `wordmarkStyle` | `"blocks"` | The wordmark's style (see below). |
| `symbolParts` | `[]` | Advanced: two images (outer, inner) on the same canvas, animated separately in the "assemble" animation. |
| `tintLogo` | `true` | Recolor the logo and symbol to your theme. Set `false` to keep a colored logo's own colors. |
| `birthday` | `""` | `"MM-DD"` for a birthday greeting. |
| `sounds` | `true` | Lock, typing, unlock and wrong-password sounds. They're silent when your output is muted and during quiet hours (23:00–07:00). |
| `typingSound` | `"shuffle"` | `shuffle`, `pulse`, `phase`, `flux`, `grain`, `drift`, `circuit` or `off`. Shuffle uses every set before repeating and chooses once per real lock. Typing sounds are silent with reduced motion. Earlier development names are accepted as aliases. |
| `weather` | `true` | Shows weather after unlocking, from [wttr.in](https://wttr.in), the same service as Omarchy's weather widget. This sends a request from your IP at most every 30 minutes (see [Why it's safe](#why-its-safe)). |
| `powerDown` | `true` | The CRT shut-off on lock. It briefly screenshots your screen to `$XDG_RUNTIME_DIR` (RAM, user-only) and deletes it after. |
| `legendary` | `true` | The 2% gold unlock. |
| `greeting` | `true` | The typed status line, the greeting and the weather/battery line after an unlock. `false` plays just the symbol. |
| `unlockBackdrop` | `true` | The blurred backdrop behind the unlock animation. `false` fades it away right after you unlock, so the symbol plays over your desktop and the windows you had open. |
| `unlockAnimation` | `true` | `false` unlocks immediately after successful authentication, without the 360 ms visual handoff delay or desktop splash. Preview buttons still let you inspect animations. |
| `unlockDuration` | `0` | Maximum desktop overlay time, in whole milliseconds: `0` keeps natural timing, or `500`–`8000` sets a cap (Settings shows seconds). Shorter sequences can finish earlier. Does not change the lock release time. |
| `clock` | `true` | The clock and date on the lock screen. |
| `clockFormat` | `"12h"` | `"12h"` shows the time with AM/PM, `"24h"` shows `00:00`–`23:59` (Settings → Lock screen → **Clock**). |
| `typingEffect` | `"cells"` | What the logo does while you type: `"cells"`, `"scanline"`, `"liquid"`, `"decrypt"`, `"equalizer"`, `"sweep"`, `"pulse"`, `"off"`, or `"shuffle"` for a different one each lock (see [Typing effects](#typing-effects)). |
| `handoff` | `"shuffle"` | How the logo hands over to the symbol at unlock: `"fallback"`, `"liftoff"`, `"slide"`, `"flip"`, `"dissolve"`, `"split"`, `"blinds"`, `"scatter"`, `"wipe"`, `"glitch"`, `"poweroff"`, `"flythrough"`, `"fold"`, `"drop"`, `"pixelate"`, or `"shuffle"` (see [Transitions](#transitions)). |
| `motion` | `"auto"` | Calmer animations: fades instead of big motion, on the lock screen and the unlock. `"auto"` follows Hyprland's `animations:enabled`, `"full"` always animates, `"reduced"` always calms. |
| `brandingPresets` | `[]` | Saved looks. Written by Settings → Presets; see [Brand presets](#brand-presets). |
| `selectedPreset` | `""` | The id of the preset in use. |
| `presetMode` | `"manual"` | What happens on each lock: `"manual"` keeps the current branding, `"cycle"` goes through the presets in order, `"shuffle"` picks one without repeating the last. |

Relative paths are looked up in `~/.config/hello-lock/`, so you can drop your logo there and write `"logo": "logo.svg"`.

To check what Hello Lock is using:

```bash
omarchy-shell lock configJson
```

Sound volume and quiet hours: create `~/.config/hello-lock/sound.conf` with `VOLUME=0.5`, `QUIET_START=23` and `QUIET_END=7` (leave a value empty to turn quiet hours off). An empty file named `sounds-off` in the same folder mutes everything.

Typing sounds use optional Qt Multimedia playback with three preloaded voices;
rapid repeats are dropped rather than queued. User edits (including backspace)
make one tap; pasting makes one tap rather than one per character. Programmatic
clears and mirrored fields on other monitors stay silent. No key identity or
password content reaches the player. Volume, quiet hours and the off marker are
checked independently of typing, once per second while input is active. System
mute also applies directly to the audio output. Missing Qt Multimedia or sample
files leave typing silent and do not affect authentication. Sound design,
generation and a listening-preview command are in [sounds/README.md](sounds/README.md).

If the lock is silent but the **Play** buttons in Settings work, check the time
first: Play ignores quiet hours, while the real lock, typing included, stays
silent during them. If only typing is silent and the lock and unlock sounds
still play, open your volume mixer and check that the **Quickshell** application
stream isn't muted or turned down. Typing sounds play inside the shell, so they
appear under Quickshell rather than Hello Lock, while the other cues use
`pw-play` or `paplay` ([#8](https://github.com/denonmaryland/hello-lock/issues/8)).

</details>

<details>
<summary><strong>Check your setup</strong></summary>
<br>

```bash
~/.config/omarchy/plugins/hello-lock/bin/hello-lock-doctor
```

It checks that Hello Lock is installed, enabled and loaded, that the stock lock is off, that the PAM file is there, that `grim`, `pw-play` and the bundled fonts and sounds are present, and that your `config.json` is valid: unknown keys, wrong types, the birthday format, and whether your logo and symbol files exist. It also shows your sound settings, any leftover snapshots and whether its Omarchy menu entry is in the section your Omarchy uses (Appearance on 4.5, Style on 4.0). Every problem comes with how to fix it. Commands it suggests are quoted for the shell, and it only lists snapshot files that are Hello Lock's own: your files, with the names Hello Lock gives them.

It only reads; it changes nothing. It doesn't go online unless you add `--online`, which tests reaching wttr.in. `--json` prints machine-readable output, and `--config PATH` checks another config file. It exits 0 when all is good, 1 on warnings and 2 on problems. `bin/hello-config doctor` runs the same thing.

</details>

<details>
<summary><strong>Why it's safe: what Hello Lock changes and what it doesn't</strong></summary>
<br>

A lock screen has one job, so here is exactly what Hello Lock changes and what it doesn't.

**In the Omarchy plugin, password checking uses Omarchy's code.** Hello Lock started as a copy of Omarchy's lock service (`/usr/share/omarchy/shell/plugins/lock/Service.qml`). The two PAM contexts (`omarchy-lock-password` and `omarchy-lock-fingerprint`), the functions that send your password to PAM, the check for `/etc/pam.d/omarchy-lock-password` and the `lock` command match Omarchy's. The fingerprint flow is derived from Omarchy 4.0.6's; Omarchy 4.5 has since reworked its own fingerprint loop (retry backoff, pausing while the displays are off, recovery after resume), and those changes are not in Hello Lock yet. The only change in the password path is a sound after a failed attempt. Hello Lock's lock view is redrawn, but it only collects what you type and hands it to that same unchanged code. The Omarchy plugin adds no PAM files or authentication bypass. Experimental standalone locking uses a separate, explicitly installed PAM policy; see [its scope and setup](docs/standalone.md).

**The animation starts only after your password is accepted.** The unlock runs only when PAM reports success, from the password or the fingerprint, just like the stock lock. With unlock animations enabled, Hello Lock then dims the lock screen and starts a fixed 0.36 s timer. When it fires, the session unlocks. The timer doesn't wait for the animation, and the calls into the animation during unlock are wrapped so an error in it can't stop the unlock. The animation itself plays on your desktop after the session is already unlocked. Any key or click skips it, and it removes itself after 8.5 s at most (or sooner with a custom time cap). With `unlockAnimation: false`, successful authentication releases the lock directly and no splash is shown.

**If the animation code fails to load, the lock still works.** The unlock animation and the setup screen are loaded separately (a QML `Loader`). If either file is broken, it just doesn't appear; locking and unlocking go on as normal. The lock screen itself is part of the lock service, as in Omarchy. If that part were broken, the service wouldn't load at all; `hello-lock-doctor` tells you, and `omarchy plugin disable hello-lock && omarchy restart shell` brings the stock lock back.

**Unexpected lock loss triggers recovery.** If the compositor drops the session lock while Hello Lock still requests it, Hello Lock keeps the request and queues a new lock instead of treating the loss as an unlock. Both lock-state and secure-state loss are handled, using the recovery approach from [Omarchy PR #14988](https://github.com/omacom/omarchy/pull/14988). Recovery waits for a real output and the existing 500 ms stabilization timer. The desktop can be exposed between loss and reacquisition; this does not prevent the underlying compositor lock loss. A successful authenticated unlock clears the request before release, so it does not trigger recovery.

**Power-down snapshots use private runtime storage.** For the CRT effect, Hello Lock takes one JPEG per monitor with `grim` as you lock. `bin/hello-snapshot` requires an absolute, user-owned `XDG_RUNTIME_DIR` that other users can't read or write (traverse-only modes such as 710 or 711 are accepted); without it, the effect is skipped and `hello-lock-doctor` says why. There is no `/tmp` fallback. On a normal Omarchy session this is RAM-backed `/run/user/<uid>`. Each capture gets a unique mode-700 directory named `hello-lock-snapshot-*`, with mode-600 files and numeric filenames. Monitor names are passed as arguments, never used as paths.

The lock doesn't wait for capture. Files are removed after all monitors finish the effect, on unlock, or after a three-second cleanup timer. A capture that finishes after unlock is discarded and cleaned up. Failed or timed-out captures remove their partial files. A shell crash can leave private captures behind; a subsequent capture removes leftovers older than one minute, and the doctor reports remaining images. Set `"powerDown": false` and no screenshot is taken.

**Settings and setup never let Qt read your clipboard.** A normal Qt text field reads the whole clipboard each time it changes, even when you aren't pasting, and on Wayland that read has no size limit. So the text fields in Settings and the setup screen are read-only to Qt, and Hello Lock does the typing itself. Ctrl+V runs `bin/hello-paste`, which reads at most 4096 bytes of text within one second with `wl-paste` (from `wl-clipboard`, part of Omarchy), outside the shell. A longer paste is ignored, and pasted text becomes one line. Input methods (such as fcitx or IBus for Chinese or Japanese) and undo don't work in these fields. The lock screen's password field is unchanged.

**Weather is the only thing that goes online.** `bin/hello-status` asks [wttr.in](https://wttr.in) for the temperature and conditions, with `curl`. It sends your weather location from Omarchy's weather settings (coordinates or a place name; if you haven't set one, wttr.in guesses from your IP) and whether you want °C or °F. wttr.in sees your IP. It asks when the shell starts and when you lock, but the answer is cached for 30 minutes in `~/.cache/hello-lock/weather.json`, so that's at most one request per 30 minutes (plus a retry when a request fails). The reply is capped at 4096 bytes: reading stops there, and a longer reply counts as no weather. Set `"weather": false` and Hello Lock makes no network requests at all. Nothing else in Hello Lock connects to the network.

**Everything else is local.** The rest of the status line comes from your own machine: the battery from `/sys/class/power_supply`, the update count from the package database the Omarchy bar already downloaded (counted offline; nothing is downloaded; used only when that folder in `/tmp` is your own and not writable by others), and greetings from the date and your `birthday`. Sounds are WAV files in the plugin folder, played with `pw-play` or `paplay`.

</details>

## Typing effects

<p align="center"><img src="docs/typing-effects.gif" alt="All eight typing effects, mid-typing: cells, scanline, liquid, decrypt, equalizer, sweep, pulse, off" width="760"></p>

| Effect | As you type | Enter | Wrong password |
|---|---|---|---|
| `cells` (default) | Mosaic squares pop in with an accent flash | The rest fill in | The lit cells break loose and fall |
| `scanline` | A CRT beam burns the logo in, band by band, with a phosphor glow | The beam races to the bottom | The picture loses vertical hold, rolls, tears and collapses to a line |
| `liquid` | The logo fills like a tank; each key raises the level and sloshes the surface | Floods to the top with a ripple | Drains away with a red, rocking surface |
| `decrypt` | Scrambled slices snap into place one by one | Every slice locks in | Re-scrambles in a red glitch burst |
| `equalizer` | Bars rise like audio levels, with peak caps that hang and fall | Every bar slams to the top | The bars cascade down, the red caps last |
| `sweep` | Fills left to right behind a glowing leading edge | Snaps full with a white-to-accent flash | The edge flickers and stutters back to zero |
| `pulse` | The logo stays lit; each key sends a soft ripple through it. Shows no progress at all | One bright pulse | One red ripple |
| `off` | Just the logo | | |

`shuffle` picks a different effect each time you lock, and uses every one before repeating; all your monitors get the same one. With reduced motion (see `motion`), every effect becomes a plain fade. The password field never depends on the effect: if an effect file fails to load, the logo just stays plain.

Each effect is one QML file in `typing/` that follows a small contract, described in [`typing/README.md`](typing/README.md) along with a test bench (`typing/harness/run.sh <name>`). Liquid also ships its compiled shader (`liquid.frag.qsb`, with its source `liquid.frag`).

## Transitions

When you unlock, your logo doesn't just vanish: it stays put while the lock releases, then hands over to your unlock symbol, which comes in from behind it. There are fifteen ways it can go, shuffled so you see every one before any repeats:

| Transition | The logo | The symbol |
|---|---|---|
| `fallback` | Shrinks back, sinks and fades | Grows up from behind |
| `liftoff` | Rises away | Rises in from below |
| `slide` | Slides out left | Slides in from the right |
| `flip` | Turns edge-on like a card | Finishes the turn |
| `dissolve` | Blurs away | Grows gently in |
| `split` | Splits into top and bottom halves | Grows out of the gap |
| `blinds` | Slides away in strips, left and right | Grows up from behind |
| `scatter` | Breaks into tiles that drift apart | Grows out of the middle |
| `wipe` | Erased by a sweeping scan line | Waiting behind it |
| `glitch` | Splits into colour ghosts, tears and cuts out | Snaps in |
| `poweroff` | Collapses to a line, then a dot | Grows from the dot |
| `flythrough` | Rushes past you | Comes from far away |
| `fold` | Folds into the middle | Unfolds out of it |
| `drop` | Falls away with a tilt | Drops in from above |
| `pixelate` | Breaks up into big pixels | Grows up from behind |

There's no choice to make in setup; to pin one, pick it in Settings → Unlock → Transition (or set `handoff`). They play alongside the unlock animation on the screen you're using. Other screens, and reduced motion, get a plain crossfade. Each transition is one QML file in `handoff/` following the contract in [`handoff/README.md`](handoff/README.md); if one fails to load, the logo simply falls back.

<details>
<summary><strong>Wordmark styles</strong></summary>
<br>

`omarchy` (the Omarchy logo's font, letters only), `blocks`, `outline`, `scanline` (CRT stripes), `led` (dot matrix), `tiles` (mosaic), `split` (stencil cut), `italic`, `wide`, `glitch` and `shadow` (pixel drop-shadow). Every style is a single-colour silhouette, so it tints to your theme and works in every unlock animation. You can also render one yourself:

```bash
~/.config/omarchy/plugins/hello-lock/bin/hello-wordmark "ADA 42" ~/.config/hello-lock/wordmark.svg --style led
```

</details>

<details>
<summary><strong>Notes</strong></summary>
<br>

- What changed in each version: [CHANGELOG.md](CHANGELOG.md).
- Hello Lock is a copy of Omarchy's lock service with the visuals added on top. If Omarchy fixes something in its own lock screen, that fix won't reach Hello Lock until Hello Lock is updated.
- The multi-monitor timing (power-down ripple, quieter unlock on other screens) is built for several monitors but so far has only been tested on a single laptop screen.
- Works with Omarchy 4.0.x and 4.5. On 4.5 the menu entry lives under Appearance, and a video wallpaper shows on the lock screen as its still frame, made by Omarchy 4.5's own lock poster script (`shell/plugins/lock/poster.sh`, cached in `~/.cache/omarchy/lock-poster`), exactly as the stock 4.5 lock does; nothing plays behind the lock. Without that script (Omarchy 4.0) the wallpaper is handled as before.
- Requires Omarchy's Quickshell-based shell. It uses `grim` (power-down effect), `pw-play` or `paplay` (lock/unlock sounds) and `python3` (status line), which ship with Omarchy. Optional typing sounds use the `QtMultimedia` QML module (`qt6-multimedia` on Arch); they stay silent when it is unavailable.

</details>

<details>
<summary><strong>Credits</strong></summary>
<br>

- Built on Omarchy's lock screen plugin (MIT, © David Heinemeier Hansson).
- The **Omarchy** wordmark style uses the FIGlet font **Delta Corps Priest 1 by CoSMiC cHiLD**, created with [patorjk.com's FIGFont Editor](http://patorjk.com/figfont-editor) and the font Omarchy's logo is drawn from (`wordmark/delta-corps-priest-1.flf`, unmodified, with its author header). Thank you, CoSMiC cHiLD.
- The `@omarchy` unlock symbol is traced from Omarchy's own icon (`/usr/share/omarchy/icon.txt`, MIT). The other built-in symbols are original pixel art drawn for this project. Their grids live in `symbols/build.py`.
- The other wordmark styles use *Hello Blocks* (`wordmark/glyphs.py`), an original A–Z/0–9 pixel alphabet drawn for this project, rendered by `bin/hello-wordmark`.
- Fonts: [Oxanium](https://fonts.google.com/specimen/Oxanium) and [Share Tech Mono](https://fonts.google.com/specimen/Share+Tech+Mono), SIL Open Font License 1.1.
- Typography: Oxanium is used for the clock and prominent greetings; Share Tech Mono for supporting/status text; general controls follow Omarchy's configured UI font. The **MARY** wordmark in example captures is custom logo artwork traced into SVG paths, not a bundled font or a downloadable typeface. It is separate from the built-in generated wordmark styles.
- Lock, unlock and wrong-password cues are synthesized by `sounds/generate-cues.py`, and typing sounds by `sounds/generate-typing.py`, both with Python's standard library. No sampled or downloaded audio is used; both packs are part of this project. `sounds/peaks.py` precomputes the waveforms Settings draws (`settings/SoundPeaks.js`).

MIT License; see [LICENSE](LICENSE). Third-party licenses and credits: [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

</details>

<details>
<summary><strong>Development checks</strong></summary>
<br>

```bash
python3 -m unittest discover -s tests -v
node tests/test_service.js
python3 tests/run-preview.py
python3 tests/run-settings-close.py
```

The tests use disposable settings and a fake compositor. The preview launcher
prints a temporary path; control it using `qs ipc -p PATH call review status`,
`effect cells 6 false`, `submit`, `failure`, `unlocking true`, `onboarding`,
`wordmark ADA led`, `unlock 10 true`, `hide`, or `quit`. Each command follows
`call review`. `settings '{"name":"Ada"}' 2` opens Settings on a section (0–7)
with that config; `settingsSection N`, `settingsSet KEY VALUE` and
`settingsState` drive it, and `settingsStage ACTION [ARG]` runs a preview action
(`play`, `playUnlock`, `playTransition`, `type`, `clear`, `playAll`).
`logo PATH`, `fullscreen true` and `prime` check the unlock handoff: the lock
view's settled frame should match the primed splash pixel for pixel.
It loads the actual visual components with installed Omarchy theme modules,
compiles but never instantiates the lock service, and exits after two minutes
without activity. `saveSetup` writes only its disposable config.

See [the review record](docs/code-review-2026-10-25.md) for the skill comparison,
fixes, validation evidence, and remaining limits. Real authentication and
multi-monitor behavior still require separate manual verification.

The settings-close regression check requires a running Wayland desktop. It uses
disposable settings and Settings.qml only to check debounced writes before close
or setup, reopening, custom-symbol restoration, and failed-write behavior. It does
not load the lock service or exercise native mouse interactions.

</details>

<br>

<div align="center">
<sub>MIT licensed · built on <a href="https://omarchy.org">Omarchy</a>'s lock screen · made by <a href="https://github.com/denonmaryland">denonmaryland</a></sub>
</div>
