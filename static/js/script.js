// Animation de la barre de progression
document.addEventListener('DOMContentLoaded', function() {
    const form = document.getElementById('demandeForm');
    
    if (form) {
        form.addEventListener('submit', function() {
            const progressFill = document.getElementById('progressFill');
            let width = 0;
            const interval = setInterval(() => {
                width += 10;
                if (progressFill) {
                    progressFill.style.width = width + '%';
                }
                if (width >= 100) clearInterval(interval);
            }, 150);
        });
    }
    
    // Vérification en temps réel des actes (API)
    const acteInput = document.getElementById('id_numero_acte');
    const nomInput = document.getElementById('id_citoyen_nom');
    const prenomInput = document.getElementById('id_citoyen_prenom');
    
    if (acteInput && nomInput && prenomInput) {
        const checkActe = async () => {
            const acte = acteInput.value;
            const nom = nomInput.value;
            const prenom = prenomInput.value;
            
            if (acte.length > 5 && nom.length > 1 && prenom.length > 1) {
                try {
                    const response = await fetch('/api/verifier-acte/', {
                        method: 'POST',
                        headers: {
                            'Content-Type': 'application/json',
                            'X-CSRFToken': getCookie('csrftoken')
                        },
                        body: JSON.stringify({
                            numero_acte: acte,
                            nom: nom,
                            prenom: prenom
                        })
                    });
                    const data = await response.json();
                    const resultDiv = document.getElementById('verificationResult');
                    if (data.valide) {
                        resultDiv.style.display = 'block';
                        resultDiv.innerHTML = `<div class="success">✅ ${data.message}</div>`;
                    } else if (acte.length > 8) {
                        resultDiv.style.display = 'block';
                        resultDiv.innerHTML = `<div class="error">❌ ${data.message}</div>`;
                    }
                } catch(e) {
                    console.log('Erreur vérification:', e);
                }
            }
        };
        
        acteInput.addEventListener('blur', checkActe);
        nomInput.addEventListener('blur', checkActe);
        prenomInput.addEventListener('blur', checkActe);
    }
});

function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== '') {
        const cookies = document.cookie.split(';');
        for (let i = 0; i < cookies.length; i++) {
            const cookie = cookies[i].trim();
            if (cookie.substring(0, name.length + 1) === (name + '=')) {
                cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                break;
            }
        }
    }
    return cookieValue;
}