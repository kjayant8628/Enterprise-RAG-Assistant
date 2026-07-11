// Wait for the entire page to load before running the script
document.addEventListener('DOMContentLoaded', () => {

    // --- SELECTING ELEMENTS ---
    const signupForm = document.getElementById('signup-form');
    const loginForm = document.getElementById('login-form');
    const showLoginLink = document.getElementById('show-login');
    const showSignupLink = document.getElementById('show-signup');
    
    // --- EVENT LISTENERS FOR TOGGLING FORMS ---
    showLoginLink.addEventListener('click', (event) => {
        event.preventDefault(); 
        signupForm.classList.add('hidden');
        loginForm.classList.remove('hidden');
    });

    showSignupLink.addEventListener('click', (event) => {
        event.preventDefault();
        loginForm.classList.add('hidden');
        signupForm.classList.remove('hidden');
    });

    // --- SIGNUP FORM LOGIC ---
    const signupUsernameInput = document.getElementById('signup-username');
    const signupEmailInput = document.getElementById('signup-email');
    const signupFullnameInput = document.getElementById('signup-fullname');
    const signupPasswordInput = document.getElementById('signup-password');
    const signupMessage = document.getElementById('signup-message');

    signupForm.addEventListener('submit', async (event) => {
        event.preventDefault();
        signupMessage.textContent = '';
        signupMessage.className = 'message'; // Reset class

        const username = signupUsernameInput.value;
        const email = signupEmailInput.value;
        const fullName = signupFullnameInput.value;
        const password = signupPasswordInput.value;

        try {
            const response = await fetch('http://127.0.0.1:8000/signup', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    username: username,
                    email: email,
                    full_name: fullName,
                    password: password,
                }),
            });
            const data = await response.json();
            if (response.ok) {
                signupMessage.className = 'message success';
                signupMessage.textContent = "Signup successful! Please check terminal for verification link.";
                signupForm.reset();
            } else {
                signupMessage.className = 'message error';
                signupMessage.textContent = `Error: ${data.detail || 'An unknown error occurred.'}`;
            }
        } catch (error) {
            signupMessage.className = 'message error';
            signupMessage.textContent = 'Failed to connect to the server.';
            console.error('Signup fetch error:', error);
        }
    });

    // --- LOGIN FORM LOGIC ---
    const loginUsernameInput = document.getElementById('login-username');
    const loginPasswordInput = document.getElementById('login-password');
    const loginMessage = document.getElementById('login-message');

    loginForm.addEventListener('submit', async (event) => {
        event.preventDefault(); 
        loginMessage.textContent = '';
        loginMessage.className = 'message'; // Reset class

        const formData = new FormData();
        formData.append('username', loginUsernameInput.value);
        formData.append('password', loginPasswordInput.value);

        try {
            const response = await fetch('http://127.0.0.1:8000/token', {
                method: 'POST',
                body: formData, 
            });
            const data = await response.json();
            if (response.ok) {
                loginMessage.className = 'message success';
                loginMessage.textContent = "Login Successful! Token received.";
                console.log('Received Token:', data.access_token);
                loginForm.reset();
            } else {
                loginMessage.className = 'message error';
                loginMessage.textContent = `Error: ${data.detail || 'An unknown error occurred.'}`;
            }
        } catch (error) {
            loginMessage.className = 'message error';
            loginMessage.textContent = 'Failed to connect to the server.';
            console.error('Login fetch error:', error);
        }
    });
});