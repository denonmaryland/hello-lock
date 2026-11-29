import QtQuick
import Quickshell.Io
import "TypingSounds.js" as TypingSounds

// Loaded independently: audio feedback must never affect locking.
// This component receives only an edit pulse, never text, keys or length.
Item {
  id: root
  property string pluginDir: ""
  property string family: "pulse"
  property bool engaged: false
  property bool allowed: false
  property real volume: 0
  property int nextVoice: 0
  property real lastTick: 0
  property real policyValidUntil: 0
  readonly property bool validFamily: TypingSounds.families.indexOf(family) >= 0

  readonly property int readyVoices: {
    var count = 0
    for (var i = 0; i < voices.count; i++) {
      var voice = voices.itemAt(i)
      if (voice && voice.effect.status === 2) count++
    }
    return count
  }

  function stop() {
    for (var i = 0; i < voices.count; i++) {
      var voice = voices.itemAt(i)
      if (voice) voice.effect.stop()
    }
    lastTick = 0
  }

  function refreshPolicy() {
    if (!engaged || policyProc.running) return
    policyProc.running = true
  }

  onEngagedChanged: {
    if (engaged) {
      refreshPolicy()
    } else {
      stop()
      allowed = false
      policyValidUntil = 0
    }
  }
  onFamilyChanged: stop()
  onAllowedChanged: if (!allowed) stop()
  Component.onCompleted: refreshPolicy()

  // Three preloaded articulations. Never interrupt a ringing voice, queue a
  // backlog or start a process per key; excess auto-repeat pulses are dropped.
  function play() {
    if (!engaged || !allowed || !validFamily || volume <= 0) return false
    var now = Date.now()
    if (now > policyValidUntil) return false
    if (now - lastTick < 35) return false
    var readyStatus = typeof SoundEffect !== "undefined" ? SoundEffect.Ready : 2
    for (var i = 0; i < voices.count; i++) {
      var index = (nextVoice + i) % voices.count
      var voice = voices.itemAt(index)
      if (!voice || voice.effect.status !== readyStatus || voice.effect.playing) continue
      voice.effect.play()
      nextVoice = (index + 1) % voices.count
      lastTick = now
      return true
    }
    return false
  }

  readonly property string resolvedDir: {
    if (root.pluginDir && root.pluginDir.length > 0) return root.pluginDir
    return decodeURIComponent(String(Qt.resolvedUrl(".")).replace(/^file:\/\//, "")).replace(/\/$/, "")
  }

  Repeater {
    id: voices
    model: 3
    Item {
      required property int index
      property alias effect: effect
      QtObject {
        id: effect
        readonly property int status: root.validFamily ? 2 : 0
        readonly property bool playing: voiceProc.running
        function play() {
          var file = root.resolvedDir + "/sounds/type-" + root.family + "-" + (index + 1) + ".wav"
          voiceProc.command = ["pw-play", "--volume", String(root.volume), file]
          voiceProc.running = false
          voiceProc.running = true
        }
        function stop() {
          voiceProc.running = false
        }
      }
      Process {
        id: voiceProc
      }
    }
  }

  // Use the existing helper's policy, including the off marker and quiet
  // hours. Poll only while engaged, independent of typing; fail silent.
  Timer {
    interval: 15000
    repeat: true
    running: root.engaged
    onTriggered: root.refreshPolicy()
  }
  Process {
    id: policyProc
    command: [root.resolvedDir + "/bin/hello-sound", "--policy"]
    stdout: StdioCollector { id: policyOutput; waitForEnd: true }
    onExited: function(code) {
      if (!root.engaged || code !== 0) { root.allowed = false; return }
      try {
        var policy = JSON.parse(policyOutput.text)
        if (typeof policy.volume !== "number" || !isFinite(policy.volume)) { root.allowed = false; return }
        root.volume = Math.max(0, Math.min(1, policy.volume))
        root.policyValidUntil = Date.now() + 30000
        root.allowed = policy.enabled === true
      } catch (e) { root.allowed = false }
    }
  }
}
