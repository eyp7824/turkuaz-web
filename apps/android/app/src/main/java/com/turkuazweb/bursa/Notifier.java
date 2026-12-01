package com.turkuazweb.bursa;

import android.app.Notification;
import android.app.NotificationChannel;
import android.app.NotificationManager;
import android.app.PendingIntent;
import android.content.ContentResolver;
import android.content.Context;
import android.content.Intent;
import android.media.AudioAttributes;
import android.net.Uri;

/** Dört bildirim türü, her birinin kendi sesi: ziyaret, WhatsApp, arama, e-posta. */
final class Notifier {
    private static final String[][] TYPES = {
        // kind, channel id, sound resource, channel title
        {"visit", "tw_visit_v2", "snd_visit", "Yeni ziyaretçi"},
        {"whatsapp", "tw_whatsapp_v2", "snd_whatsapp", "WhatsApp tıklaması"},
        {"phone", "tw_phone_v2", "snd_phone", "Arama tıklaması"},
        {"email", "tw_email_v2", "snd_email", "E-posta tıklaması"}};
    private Notifier() {}

    /** Başlık/etiket metninden türü bulur. */
    static String kindOf(String text) {
        String t = text == null ? "" : text.toLowerCase(java.util.Locale.ROOT);
        if (t.contains("whatsapp") || t.contains("📲") || t.contains("💬")) return "whatsapp";
        if (t.contains("telefon") || t.contains("arama") || t.contains("📞") || t.contains("☎")) return "phone";
        if (t.contains("e-posta") || t.contains("✉")) return "email";
        return "visit";
    }

    static void ensureChannels(Context c) {
        NotificationManager nm = (NotificationManager) c.getSystemService(Context.NOTIFICATION_SERVICE);
        if (nm == null) return;
        for (String[] t : TYPES) {
            NotificationChannel ch = new NotificationChannel(t[1], t[3], NotificationManager.IMPORTANCE_HIGH);
            Uri sound = Uri.parse(ContentResolver.SCHEME_ANDROID_RESOURCE + "://" + c.getPackageName()
                    + "/raw/" + t[2]);
            ch.setSound(sound, new AudioAttributes.Builder()
                    .setUsage(AudioAttributes.USAGE_NOTIFICATION)
                    .setContentType(AudioAttributes.CONTENT_TYPE_SONIFICATION).build());
            ch.enableVibration(true);
            nm.createNotificationChannel(ch);
        }
    }

    static void show(Context c, String kind, String title, String message, int id) {
        NotificationManager nm = (NotificationManager) c.getSystemService(Context.NOTIFICATION_SERVICE);
        if (nm == null) return;
        ensureChannels(c);
        String channel = TYPES[0][1];
        for (String[] t : TYPES) if (t[0].equals(kind)) channel = t[1];
        Intent open = new Intent(c, MainActivity.class);
        open.setFlags(Intent.FLAG_ACTIVITY_NEW_TASK | Intent.FLAG_ACTIVITY_CLEAR_TOP | Intent.FLAG_ACTIVITY_SINGLE_TOP);
        PendingIntent tap = PendingIntent.getActivity(c, 7, open,
                PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE);
        Notification n = new Notification.Builder(c, channel)
                .setSmallIcon(R.drawable.tw_notif)
                .setContentTitle(title)
                .setContentText(message)
                .setStyle(new Notification.BigTextStyle().bigText(message))
                .setContentIntent(tap).setAutoCancel(true).build();
        nm.notify(id, n);
    }
}
