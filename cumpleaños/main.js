const page = document.body.dataset.page;

if (page === 'invitation') {
    const acceptButton = document.getElementById('accept-button');
    if (acceptButton) {
        acceptButton.addEventListener('click', () => {
            window.location.href = 'encuesta.html';
        });
    }
}

if (page === 'survey') {
    const firebaseConfig = {
        apiKey: 'TU_API_KEY',
        authDomain: 'TU_PROYECTO.firebaseapp.com',
        databaseURL: 'https://TU_PROYECTO-default-rtdb.firebaseio.com',
        projectId: 'TU_PROYECTO',
        storageBucket: 'TU_PROYECTO.appspot.com',
        messagingSenderId: 'TU_MENSAJE_ID',
        appId: 'TU_APP_ID'
    };

    import('https://www.gstatic.com/firebasejs/9.23.0/firebase-app.js').then(({ initializeApp }) => {
        return Promise.all([
            initializeApp(firebaseConfig),
            import('https://www.gstatic.com/firebasejs/9.23.0/firebase-database.js')
        ]);
    }).then(([app, databaseModule]) => {
        const db = databaseModule.getDatabase(app);
        const guestListRef = databaseModule.ref(db, 'guestList');
        const form = document.getElementById('survey-form');
        const result = document.getElementById('result');

        if (!form || !result) {
            return;
        }

        form.addEventListener('submit', async (event) => {
            event.preventDefault();
            const name = document.getElementById('name').value.trim();
            const email = document.getElementById('email').value.trim();
            const phone = document.getElementById('phone').value.trim();
            const attendance = document.getElementById('attendance').value;
            const comments = document.getElementById('comments').value.trim();

            if (!name || !email) {
                result.textContent = 'Por favor completa nombre y email.';
                result.classList.add('error');
                return;
            }

            result.textContent = 'Guardando invitado...';
            result.classList.remove('error');

            try {
                const newGuestRef = databaseModule.push(guestListRef);
                await databaseModule.set(newGuestRef, {
                    name,
                    email,
                    phone,
                    attendance,
                    comments,
                    createdAt: databaseModule.serverTimestamp()
                });
                result.textContent = 'Invitado guardado correctamente.';
                form.reset();
            } catch (error) {
                result.textContent = 'Error guardando invitado: ' + error.message;
                result.classList.add('error');
                console.error(error);
            }
        });
    }).catch((error) => {
        const result = document.getElementById('result');
        if (result) {
            result.textContent = 'No se pudo cargar Firebase. Revisa la configuración.';
            result.classList.add('error');
        }
        console.error(error);
    });
}
