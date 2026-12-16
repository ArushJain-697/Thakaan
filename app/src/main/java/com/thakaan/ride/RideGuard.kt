package com.thakaan.ride

import com.thakaan.risk.Lang
import com.thakaan.risk.Level

/** Why the rider is being asked to pull over. Ordered: a later reason is more urgent. */
enum class PullOverReason { DROWSY, STRAINED, DANGER }

enum class GuardSayKind { PULL_OVER, PULL_OVER_AGAIN, STOPPED }

/** One spoken line for the riding screen. [reason] is null only for [GuardSayKind.STOPPED]. */
class GuardSay(val kind: GuardSayKind, val reason: PullOverReason?)

/**
 * Tells a rider to pull over, by voice, when riding has stopped being safe: drowsy signs from the camera, or a strain level of
 * Strained or Danger. A rider cannot read a banner at speed, so the screen alone is not enough.
 *
 * - The first time a reason appears while the rider is moving, say [GuardSayKind.PULL_OVER].
 * - If the rider is still moving [REPEAT_SEC] later, say it again ([GuardSayKind.PULL_OVER_AGAIN]) and count it as ignored.
 *   A more urgent reason (Strained to Danger) is said at once.
 * - Once the rider has been stopped for [STOP_HOLD_SEC], say [GuardSayKind.STOPPED] once and clear the drowsy flag: the
 *   rider rests, and the pickup check decides whether they ride on.
 *
 * Fail-safe: with no speed reading the rider is treated as moving, so a lost GPS fix never silences a warning. A level that
 * falls back below Strained clears that reason only; drowsiness stays flagged until the rider actually stops.
 */
class RideGuard {
    private var drowsy = false
    private var lastSaidSec: Double? = null
    private var lastReason: PullOverReason? = null
    private var stoppedSince: Double? = null
    private var warnedSinceStop = false
    var ignored = 0; private set

    fun onTick(tSec: Double, speedMs: Double?, level: Level, drowsyNow: Boolean): GuardSay? {
        if (drowsyNow) drowsy = true
        val moving = speedMs == null || speedMs >= MOVING_MS
        if (moving) stoppedSince = null else if (stoppedSince == null) stoppedSince = tSec

        val stopped = stoppedSince?.let { tSec - it >= STOP_HOLD_SEC } == true
        if (stopped) {
            drowsy = false
            val said = if (warnedSinceStop) GuardSay(GuardSayKind.STOPPED, null) else null
            warnedSinceStop = false; lastSaidSec = null; lastReason = null
            return said
        }
        val reason = when {
            level == Level.DANGER -> PullOverReason.DANGER
            level == Level.STRAINED -> PullOverReason.STRAINED
            drowsy -> PullOverReason.DROWSY
            else -> null
        }
        if (reason == null) { lastReason = null; return null }
        if (!moving) return null // slowing down already: let them stop

        val last = lastSaidSec
        val prev = lastReason
        return when {
            last == null || prev == null || reason > prev -> { say(tSec, reason); GuardSay(GuardSayKind.PULL_OVER, reason) }
            tSec - last >= REPEAT_SEC -> { say(tSec, reason); ignored++; GuardSay(GuardSayKind.PULL_OVER_AGAIN, reason) }
            else -> null
        }
    }

    private fun say(tSec: Double, reason: PullOverReason) { lastSaidSec = tSec; lastReason = reason; warnedSinceStop = true }

    companion object {
        const val MOVING_MS = 2.0      // about 7 km/h
        const val STOP_HOLD_SEC = 10.0
        const val REPEAT_SEC = 60.0
    }
}

/**
 * The guard's spoken lines. Each pull-over line names the time it costs (project invariant: every alert states its time cost).
 * Hindi, Kannada, Tamil and Telugu wording still needs a native speaker's review before riders hear it.
 */
object RideLines {
    private val reasons: Map<Lang, Map<PullOverReason, String>> = mapOf(
        Lang.EN to mapOf(
            PullOverReason.DROWSY to "You look sleepy. Pull over safely and rest. It takes ${RideFitness.REST_MIN} minutes.",
            PullOverReason.STRAINED to "The heat is getting to you. Pull over in shade and drink water. It takes ${RideFitness.REST_MIN} minutes.",
            PullOverReason.DANGER to "Danger. Stop riding now. Pull over in shade. It takes ${RideFitness.REST_DANGER_MIN} minutes.",
        ),
        Lang.HI to mapOf(
            PullOverReason.DROWSY to "आपको नींद आ रही है। सुरक्षित जगह रुककर आराम करें। इसमें ${RideFitness.REST_MIN} मिनट लगेंगे।",
            PullOverReason.STRAINED to "गर्मी आप पर असर कर रही है। छाँव में रुककर पानी पिएँ। इसमें ${RideFitness.REST_MIN} मिनट लगेंगे।",
            PullOverReason.DANGER to "खतरा। अभी गाड़ी चलाना बंद करें। छाँव में रुकें। इसमें ${RideFitness.REST_DANGER_MIN} मिनट लगेंगे।",
        ),
        Lang.KN to mapOf(
            PullOverReason.DROWSY to "ನಿಮಗೆ ನಿದ್ದೆ ಬರುತ್ತಿದೆ. ಸುರಕ್ಷಿತವಾಗಿ ನಿಲ್ಲಿಸಿ ವಿಶ್ರಾಂತಿ ಮಾಡಿ. ಇದಕ್ಕೆ ${RideFitness.REST_MIN} ನಿಮಿಷ ಬೇಕು.",
            PullOverReason.STRAINED to "ಬಿಸಿಲು ನಿಮ್ಮ ಮೇಲೆ ಪರಿಣಾಮ ಬೀರುತ್ತಿದೆ. ನೆರಳಿನಲ್ಲಿ ನಿಲ್ಲಿಸಿ ನೀರು ಕುಡಿಯಿರಿ. ಇದಕ್ಕೆ ${RideFitness.REST_MIN} ನಿಮಿಷ ಬೇಕು.",
            PullOverReason.DANGER to "ಅಪಾಯ. ಈಗಲೇ ವಾಹನ ಚಲಾಯಿಸುವುದನ್ನು ನಿಲ್ಲಿಸಿ. ನೆರಳಿನಲ್ಲಿ ನಿಲ್ಲಿ. ಇದಕ್ಕೆ ${RideFitness.REST_DANGER_MIN} ನಿಮಿಷ ಬೇಕು.",
        ),
        Lang.TA to mapOf(
            PullOverReason.DROWSY to "உங்களுக்கு தூக்கம் வருகிறது. பாதுகாப்பாக நிறுத்தி ஓய்வெடுங்கள். இதற்கு ${RideFitness.REST_MIN} நிமிடம் ஆகும்.",
            PullOverReason.STRAINED to "வெயில் உங்களைப் பாதிக்கிறது. நிழலில் நிறுத்தி தண்ணீர் குடியுங்கள். இதற்கு ${RideFitness.REST_MIN} நிமிடம் ஆகும்.",
            PullOverReason.DANGER to "ஆபத்து. இப்போதே வண்டி ஓட்டுவதை நிறுத்துங்கள். நிழலில் நில்லுங்கள். இதற்கு ${RideFitness.REST_DANGER_MIN} நிமிடம் ஆகும்.",
        ),
        Lang.TE to mapOf(
            PullOverReason.DROWSY to "మీకు నిద్ర వస్తోంది. సురక్షితంగా ఆపి విశ్రాంతి తీసుకోండి. దీనికి ${RideFitness.REST_MIN} నిమిషాలు పడుతుంది.",
            PullOverReason.STRAINED to "ఎండ మీపై ప్రభావం చూపుతోంది. నీడలో ఆపి నీళ్లు తాగండి. దీనికి ${RideFitness.REST_MIN} నిమిషాలు పడుతుంది.",
            PullOverReason.DANGER to "ప్రమాదం. ఇప్పుడే బండి నడపడం ఆపండి. నీడలో ఆగండి. దీనికి ${RideFitness.REST_DANGER_MIN} నిమిషాలు పడుతుంది.",
        ),
    )
    private val again = mapOf(
        Lang.EN to "Please pull over now.",
        Lang.HI to "कृपया अभी रुक जाइए।",
        Lang.KN to "ದಯವಿಟ್ಟು ಈಗಲೇ ನಿಲ್ಲಿಸಿ.",
        Lang.TA to "தயவுசெய்து இப்போதே நிறுத்துங்கள்.",
        Lang.TE to "దయచేసి ఇప్పుడే ఆపండి.",
    )
    private val stopped = mapOf(
        Lang.EN to "Good. Rest and drink water. Check again before you ride.",
        Lang.HI to "बहुत अच्छा। आराम करें और पानी पिएँ। चलाने से पहले फिर से जाँच करें।",
        Lang.KN to "ಒಳ್ಳೆಯದು. ವಿಶ್ರಾಂತಿ ಮಾಡಿ, ನೀರು ಕುಡಿಯಿರಿ. ಹೊರಡುವ ಮೊದಲು ಮತ್ತೆ ಪರೀಕ್ಷಿಸಿ.",
        Lang.TA to "நல்லது. ஓய்வெடுத்து தண்ணீர் குடியுங்கள். மீண்டும் ஓட்டும் முன் சோதித்துக் கொள்ளுங்கள்.",
        Lang.TE to "మంచిది. విశ్రాంతి తీసుకుని నీళ్లు తాగండి. మళ్లీ నడిపే ముందు పరీక్ష చేసుకోండి.",
    )

    fun line(say: GuardSay, lang: Lang): String = when (say.kind) {
        GuardSayKind.PULL_OVER -> reasons.getValue(lang).getValue(say.reason!!)
        GuardSayKind.PULL_OVER_AGAIN -> again.getValue(lang) + " " + reasons.getValue(lang).getValue(say.reason!!)
        GuardSayKind.STOPPED -> stopped.getValue(lang)
    }
}
