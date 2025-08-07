const key = 3; // Caesar Cipher Shift Key

// Modified Caesar Cipher (Shift only letters, digits, and symbols)
function encrypt(text) {
  return text
    .split("")
    .map(char => String.fromCharCode(char.charCodeAt(0) + key))
    .join("");
}

function decrypt(text) {
  return text
    .split("")
    .map(char => String.fromCharCode(char.charCodeAt(0) - key))
    .join("");
}

function clearRegister() {
  document.getElementById("regUsername").value = "";
  document.getElementById("regPassword").value = "";
  document.getElementById("confirmPassword").value = "";
}

function showLogin() {
  document.getElementById("registerForm").style.display = "none";
  document.getElementById("loginForm").style.display = "block";
}

function showRegister() {
  document.getElementById("registerForm").style.display = "block";
  document.getElementById("loginForm").style.display = "none";
}

function validatePassword(password) {
  const regex = /^(?=.*[A-Z])(?=.*\d)(?=.*[\W_]).{8,}$/;
  return regex.test(password);
}

function storeUser() {
  const username = document.getElementById("regUsername").value.trim();
  const password = document.getElementById("regPassword").value;
  const confirmPassword = document.getElementById("confirmPassword").value;

  if (!username || !password || !confirmPassword) {
    alert("All fields are required!");
    return;
  }

  if (password !== confirmPassword) {
    alert("Passwords do not match!");
    return;
  }

  if (!validatePassword(password)) {
    alert("Password must be at least 8 characters long, include one capital letter, one number, and one special character.");
    return;
  }

  const encryptedPassword = encrypt(password);
  localStorage.setItem(username, encryptedPassword);

  alert("Registration Successful!");
  clearRegister();
}

function checkLogin() {
  const username = document.getElementById("loginUsername").value.trim();
  const password = document.getElementById("loginPassword").value;

  if (!username || !password) {
    alert("Please enter username and password.");
    return;
  }

  const storedEncryptedPassword = localStorage.getItem(username);
  if (!storedEncryptedPassword) {
    alert("User not found.");
    return;
  }

  const decryptedPassword = decrypt(storedEncryptedPassword);

  if (password === decryptedPassword) {
    alert("Login Successful!");
  } else {
    alert("Login Failed! Incorrect password.");
  }
}
