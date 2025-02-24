// login.js

document.addEventListener('DOMContentLoaded', function() {
    // Select the login form on the page
    const loginForm = document.querySelector('form');

    // Attach a submit event listener to the form
    loginForm.addEventListener('submit', function(event) {
        event.preventDefault(); // Prevent the form from submitting normally

        // Get the values from the email and password fields
        const email = loginForm.querySelector("input[type='email']").value;
        const password = loginForm.querySelector("input[type='password']").value;

        // Hardcoded credentials
        const correctEmail = "user@gmail.com";
        const correctPassword = "user123";

        // Check if the entered credentials match the hardcoded ones
        if (email === correctEmail && password === correctPassword) {
            alert("Login successful!");
            // Redirect the user to the test results page
            window.location.href = "/test-results/after-login/";
        } else {
            alert("Invalid credentials. Please try again.");
        }
    });
});
