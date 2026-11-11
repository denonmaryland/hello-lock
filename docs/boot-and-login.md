# Boot, login and locking

Hello Lock runs inside your desktop session. It replaces Omarchy's Quickshell
session lock, such as the screen shown after inactivity or a manual lock. It
does not replace the screens that unlock an encrypted disk or sign you in.
Those screens can also use Omarchy's logo and a password field.

| When the screen appears | What draws it on Omarchy 4.5 | Hello Lock covers it? |
| --- | --- | --- |
| During boot, asking to unlock an encrypted disk | Plymouth's boot password prompt | No |
| Before signing in, when automatic login is disabled | SDDM's Omarchy login theme | No |
| Inside the desktop session, after inactivity or a manual lock | The enabled Quickshell lock service | Yes, when Hello Lock is enabled and loaded |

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

In the [Omarchy 4.5.0 source](https://github.com/omacom/omarchy/tree/ac2690cd7be4f47e4a255f5e2e78d904d436b068):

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

Matching branding across boot and login would require separate Plymouth/SDDM
integration. It is outside the current plugin's scope; changing those paths
requires separate design and disposable-VM testing.
