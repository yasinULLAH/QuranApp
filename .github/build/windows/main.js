'use strict';
/*
 * FAIQ-UL-BAYAN QURAN STUDIO - portable Windows shell
 * Copyright (c) 2026 Yasin Ullah - Bannu Software Solutions
 *
 * Loads the Quran studio from inside the executable, fullscreen, with no
 * menu bar and no Node.js exposure to the page. Recitation audio and the
 * optional live API may use the network; all reading works fully offline.
 */
const { app, BrowserWindow, Menu, powerSaveBlocker } = require('electron');
const path = require('node:path');
const fs = require('node:fs');

const APP_TITLE = 'Faiq-ul-Bayan Quran Studio - By Yasin Ullah';
const APP_BG = '#065F46';

/* -----------------------------------------------------------------------------
 * Portable save data: everything is written next to the .exe instead of
 * %APPDATA%, so the whole thing can live on a USB stick and be moved around.
 * -------------------------------------------------------------------------- */
const portableDir = process.env.PORTABLE_EXECUTABLE_DIR;
if (portableDir) {
  try {
    const dataDir = path.join(portableDir, 'Faiq-ul-Bayan-Data');
    fs.mkdirSync(dataDir, { recursive: true });
    app.setPath('userData', dataDir);
    app.setPath('sessionData', dataDir);
  } catch (error) {
    console.warn('Portable save folder unavailable, using the default one:', error.message);
  }
}

// Recitation audio starts on the first tap; this keeps the Web Audio API
// unlocked on desktop too.
app.commandLine.appendSwitch('autoplay-policy', 'no-user-gesture-required');
app.setAppUserModelId('com.yasinullah.faiqulbayan');

let mainWindow = null;

function createWindow() {
  const win = new BrowserWindow({
    width: 1280,
    height: 800,
    minWidth: 800,
    minHeight: 600,
    show: false,
    fullscreen: true,
    fullscreenable: true,
    autoHideMenuBar: true,
    backgroundColor: APP_BG,
    title: APP_TITLE,
    webPreferences: {
      contextIsolation: true,
      nodeIntegration: false,
      sandbox: true,
      webviewTag: false,
      spellcheck: false,
      backgroundThrottling: false,
      // DevTools stay off in the shipped build; F11 handles fullscreen instead.
      devTools: false,
    },
  });

  mainWindow = win;

  Menu.setApplicationMenu(null);
  win.setMenuBarVisibility(false);
  win.loadFile(path.join(__dirname, 'www', 'index.html'));

  win.once('ready-to-show', () => {
    win.show();
    win.focus();
    if (!win.isFullScreen()) win.setFullScreen(true);
  });

  // Never navigate the shell away from the local app (external links open in
  // the system browser instead of replacing the window).
  win.webContents.setWindowOpenHandler(({ url }) => {
    if (/^https?:/i.test(url)) require('electron').shell.openExternal(url);
    return { action: 'deny' };
  });
  win.webContents.on('will-navigate', (event, url) => {
    if (!url.startsWith('file://')) event.preventDefault();
  });

  win.webContents.on('before-input-event', (event, input) => {
    if (input.type !== 'keyDown') return;
    if (input.key === 'F11') {
      event.preventDefault();
      win.setFullScreen(!win.isFullScreen());
    }
  });

  win.on('closed', () => {
    mainWindow = null;
  });
}

// Only one copy of the app at a time.
if (!app.requestSingleInstanceLock()) {
  app.quit();
} else {
  app.on('second-instance', () => {
    if (!mainWindow) return;
    if (mainWindow.isMinimized()) mainWindow.restore();
    mainWindow.focus();
  });

  app.whenReady().then(() => {
    createWindow();
    // Keep the screen awake during tilawat and hifz sessions.
    powerSaveBlocker.start('prevent-display-sleep');
  });

  app.on('window-all-closed', () => {
    app.quit();
  });
}
