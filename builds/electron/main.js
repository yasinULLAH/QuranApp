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
    protocol.handle('app', (request) => {
        const parsed = new URL(request.url);
        const decodedPath = decodeURIComponent(parsed.pathname);
        let relativePath = decodedPath.startsWith('/') ? decodedPath.slice(1) : decodedPath;
        relativePath = path.normalize(relativePath).replace(/^(\.\.[\\/])+/, '');
        const filePath = path.join(__dirname, 'app', relativePath);
        if (!filePath.startsWith(path.join(__dirname, 'app'))) {
            return new Response('Not found', { status: 404 });
        }
        return net.fetch(url.pathToFileURL(filePath).toString());
    });

    session.defaultSession.on('will-download', (event, item) => {
        try {
            const folder = path.join(app.getPath('downloads'), 'Faiq-ul-Bayan');
            fs.mkdirSync(folder, { recursive: true });
            const original = item.getFilename() || `download-${Date.now()}`;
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
