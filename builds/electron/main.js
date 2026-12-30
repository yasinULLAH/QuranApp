const { app, BrowserWindow, protocol, net, shell, session, dialog } = require('electron');
const path = require('path');
const url = require('url');
const fs = require('fs');

protocol.registerSchemesAsPrivileged([
    {
        scheme: 'app',
        privileges: {
            standard: true,
            secure: true,
            supportFetchAPI: true,
            corsEnabled: true,
            stream: true
        }
    }
]);

const APP_ORIGIN = 'app://localhost';
const APP_DIR = path.join(__dirname, 'app');

const gotLock = app.requestSingleInstanceLock();
if (!gotLock) {
    app.quit();
}

app.on('second-instance', () => {
    const win = BrowserWindow.getAllWindows()[0];
    if (win) {
        if (win.isMinimized()) win.restore();
        win.focus();
    }
});

function isInternal(target) {
    try {
        return new URL(target).protocol === 'app:';
    } catch (err) {
        return false;
    }
}

function openExternal(target) {
    try {
        if (/^https?:/i.test(target) || /^mailto:/i.test(target)) {
            shell.openExternal(target);
        }
    } catch (err) {
    }
}

function createWindow() {
    const win = new BrowserWindow({
        show: false,
        fullscreen: true,
        autoHideMenuBar: true,
        backgroundColor: '#064E3B',
        icon: path.join(__dirname, 'icon.png'),
        webPreferences: {
            nodeIntegration: false,
            contextIsolation: true,
            sandbox: true,
            webSecurity: true,
            spellcheck: false,
            backgroundThrottling: false
        }
    });

    win.removeMenu();
    win.setMenuBarVisibility(false);

    win.once('ready-to-show', () => {
        win.show();
        win.focus();
    });

    setTimeout(() => {
        try {
            if (!win.isVisible()) {
                win.show();
                win.focus();
            }
        } catch (err) {
        }
    }, 4000);

    win.loadURL(`${APP_ORIGIN}/index.html`);

    win.webContents.on('did-fail-load', (event, errorCode, errorDescription, validatedURL, isMainFrame) => {
        if (!isMainFrame) return;
        dialog.showErrorBox(
            'Faiq-ul-Bayan Quran Studio',
            `The bundled app could not be loaded.\n\n${errorDescription} (${errorCode})\n${validatedURL}`
        );
    });

    win.webContents.setWindowOpenHandler(({ url: target }) => {
        openExternal(target);
        return { action: 'deny' };
    });

    win.webContents.on('will-navigate', (event, target) => {
        if (!isInternal(target)) {
            event.preventDefault();
            openExternal(target);
        }
    });

    win.webContents.on('before-input-event', (event, input) => {
        if (input.type !== 'keyDown') return;
        if (input.key === 'F11') {
            win.setFullScreen(!win.isFullScreen());
            event.preventDefault();
        } else if (input.key === 'Escape' && win.isFullScreen()) {
            win.setFullScreen(false);
            event.preventDefault();
        }
    });
}

app.whenReady().then(() => {
    session.defaultSession.setPermissionRequestHandler((webContents, permission, callback) => {
        callback(false);
    });
    session.defaultSession.setPermissionCheckHandler(() => false);

    protocol.handle('app', (request) => {
        try {
            const parsed = new URL(request.url);
            if (parsed.protocol !== 'app:') {
                return new Response('Not found', { status: 404 });
            }
            let decodedPath;
            try {
                decodedPath = decodeURIComponent(parsed.pathname || '/');
            } catch (err) {
                return new Response('Bad request', { status: 400 });
            }
            let relativePath = decodedPath.startsWith('/') ? decodedPath.slice(1) : decodedPath;
            relativePath = path.normalize(relativePath).replace(/^(\.\.[\\/])+/, '');
            const filePath = path.join(APP_DIR, relativePath);
            const rel = path.relative(APP_DIR, filePath);
            if (rel.startsWith('..') || path.isAbsolute(rel)) {
                return new Response('Not found', { status: 404 });
            }
            return net.fetch(url.pathToFileURL(filePath).toString());
        } catch (err) {
            return new Response('Not found', { status: 404 });
        }
    });

    session.defaultSession.on('will-download', (event, item) => {
        try {
            const folder = path.join(app.getPath('downloads'), 'Faiq-ul-Bayan');
            fs.mkdirSync(folder, { recursive: true });
            const raw = item.getFilename() || `download-${Date.now()}`;
            const original = path.basename(raw).replace(/[<>:"/\\|?*\u0000-\u001F]/g, '_') || `download-${Date.now()}`;
            const dot = original.lastIndexOf('.');
            const base = dot > 0 ? original.slice(0, dot) : original;
            const ext = dot > 0 ? original.slice(dot) : '';
            let target = path.join(folder, original);
            for (let i = 1; fs.existsSync(target) && i < 500; i++) {
                target = path.join(folder, `${base}-${i}${ext}`);
            }
            item.setSavePath(target);
        } catch (err) {
        }
    });

    createWindow();

    app.on('activate', () => {
        if (BrowserWindow.getAllWindows().length === 0) {
            createWindow();
        }
    });
});

app.on('window-all-closed', () => {
    if (process.platform !== 'darwin') {
        app.quit();
    }
});
