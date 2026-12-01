# Boot, login and locking

Hello Lock runs inside your desktop session. It replaces Omarchy's Quickshell
session lock, such as the screen shown after inactivity or a manual lock. It
does not replace the screens that unlock an encrypted disk or sign you in.
Those screens can also use Omarchy's logo and a password field.

| When the screen appears | Omarchy 4.5 | Omarchy 4.6 | Hello Lock covers it? |
| --- | --- | --- | --- |
| During boot, asking to unlock an encrypted disk | Plymouth's boot password prompt | Omarchy's own boot splash | No |
| Before signing in, when automatic login is disabled | SDDM's Omarchy login theme | Omarchy's login screen, run by greetd | No |
| Inside the desktop session, after inactivity or a manual lock | The enabled Quickshell lock service | The enabled Quickshell lock service | Yes, when Hello Lock is enabled and loaded |

On Omarchy 4.6 the boot splash and the login screen are the same Omarchy
window (logo, password field and progress bar in your theme's colors), so they
look alike, but neither is the session lock. 4.6 also asks for the password of
other encrypted drives you plug in with a card inside the desktop; that card
belongs to Omarchy's shell, not to the lock screen.

The exact sequence depends on disk encryption, automatic login and local
configuration. Seeing the stock design before the desktop starts does not by
itself mean Hello Lock failed to load. A stock **session lock** after login
needs investigation.

## If the stock screen appears after a reboot

Please include these details in a bug report:

- Your Omarchy version and Hello Lock version, and whether you installed from
  the marketplace or GitHub.
- Whether the screen asks to unlock the encrypted disk or sign in, and whether
  the desktop has appeared before it. Describe the labels; no password is needed.
- Whether disk encryption and automatic login are enabled, if you know.
- Whether Hello Lock appears when you manually lock after reaching the desktop,
  and whether it also appears after inactivity.

If you are unsure which screen it is, say so. Do not change login, encryption,
PAM or automatic-login settings to troubleshoot this. Keep passwords and other
private details out of reports and screenshots.

## Why these screens are separate

On Omarchy 4.6, from the [4.6.0-rc2 source](https://github.com/omacom/omarchy/tree/v4.6.0-rc2):

- The [boot splash](https://github.com/omacom/omarchy/blob/v4.6.0-rc2/docs/boot-splash.md)
  replaces Plymouth. It runs its own Quickshell from the initramfs, before your
  desktop or its plugins exist, and answers the disk-unlock prompt itself.
- The [login screen](https://github.com/omacom/omarchy/blob/v4.6.0-rc2/default/splash/greeter)
  replaces SDDM. greetd runs it as a separate `greeter` user with its own
  Hyprland, and it hands your password to greetd and PAM.
- After sign-in, your session starts Omarchy's shell, whose service loader
  loads enabled service plugins, including Hello Lock, as on 4.5.

On Omarchy 4.5, from the [4.5.0 source](https://github.com/omacom/omarchy/tree/ac2690cd7be4f47e4a255f5e2e78d904d436b068):

- [Plymouth's theme](https://github.com/omacom/omarchy/blob/ac2690cd7be4f47e4a255f5e2e78d904d436b068/default/plymouth/omarchy.script)
  registers its own boot password callback.
- [SDDM's configuration](https://github.com/omacom/omarchy/blob/ac2690cd7be4f47e4a255f5e2e78d904d436b068/etc/sddm.conf.d/10-wayland.conf)
  starts a separate compositor for the greeter. Its
  [login theme](https://github.com/omacom/omarchy/blob/ac2690cd7be4f47e4a255f5e2e78d904d436b068/default/sddm/omarchy/Main.qml)
  submits credentials to SDDM.
- The user's [Hyprland autostart](https://github.com/omacom/omarchy/blob/ac2690cd7be4f47e4a255f5e2e78d904d436b068/default/hypr/autostart.lua)
  launches Omarchy's shell. Its
  [service loader](https://github.com/omacom/omarchy/blob/ac2690cd7be4f47e4a255f5e2e78d904d436b068/shell/shell.qml)
  loads enabled service plugins, including Hello Lock.

Matching branding across boot and login would require separate integration
with those screens (Plymouth and SDDM on 4.5; the boot splash and greetd's
login screen on 4.6). It is outside the current plugin's scope; changing those paths
requires separate design and disposable-VM testing.
