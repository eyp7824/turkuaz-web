package com.turkuazweb.bursa;

import android.app.Application;

public class TurkuazApp extends Application {
    @Override public void onCreate() {
        super.onCreate();
        PushHelper.initializeFromSavedConfig(this);
    }
}
