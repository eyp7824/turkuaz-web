package com.turkuazweb.bursa;

import android.content.Context;
import org.json.JSONObject;

/** Sahibin kendi cihazı için hazır bağlantı: ilk açılışta kayıt otomatik yapılır. */
final class Defaults {
    static final String WORKER = "https://turkuazweb-analytics.eyupbozkurt1316.workers.dev";
    static final String KEY = "BXcQicXv7LJaczAv_WsFjWYmx7PRI1RSttVYrY32QB1lPRvJ";
    private Defaults() {}
    static void seed(Context context) {
        try {
            if (NativeVault.read(context, "analytics").isEmpty()) {
                JSONObject o = new JSONObject();
                o.put("worker", WORKER);
                o.put("key", KEY);
                NativeVault.save(context, "analytics", o.toString());
            }
        } catch (Exception ignored) {}
    }
}
