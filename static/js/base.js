document.addEventListener('DOMContentLoaded', function () {
    let register_form = document.getElementById('register_form');
    let login_form = document.getElementById('login_form');


    async function send_register_form() {
        try {
            let form = new FormData(register_form);
            let data = Object.fromEntries(form.entries());

            let payload = {
                name: data.name,
                last_name: data.last_name,
                email: data.email,
                phone_number: data.phone_number,
                password: data.password,
                role: data.role
            }

            if (!payload.name || !payload.email || !payload.password) throw new Error('PAYLOAD_ERROR');


            const response = await fetch('/auth/create_user', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify(payload)
            });

            const result = await response.json();


            if (!response.ok) {
                result.detail.forEach(error => {
                    console.error(`Campo ${error.loc[1]}: ${error.msg}`);
                })
                throw new Error('PYDANTIC_ERROR')
            };

            alert('Usuario registrado exitosamente');
            register_form.reset();

        } catch (error) {
            if (error.message === 'PYDANTIC_ERROR') {
                alert('Error de validación en los datos enviados. Revisa la consola para más detalles.');
            } else if (error.message === 'PAYLOAD_ERROR') {
                alert('Complete todos los campos requeridos.');
            } else {
                alert(`Error: ${error.message}`);
            }
        }
    };

    async function send_login_form() {
        console.log('SE DISPARO EL JAVASCRIPTTTTTTTTTTTTT')
        try {
            let form = new FormData(login_form);
            let data = Object.fromEntries(form.entries());

            let payload = {
                email: data.email,
                password: data.password
            }

            const response = await fetch(
                '/auth/login',
                {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json'
                    },
                    body: JSON.stringify(payload)
                }
            )

            const result = await response.json();

            if (!response.ok) {
                if (result.detail) {
                    console.error('Error de validación:', result.detail);
                }
                throw new Error('LOGIN_FORM_ERROR');
            }

            document.cookie = `access_token=${result.access_token}; path=/`;
            console.log('Cookie establecida', document.cookie);
            window.location.href = '/todos/todos-main';
        }
        catch (error) {
            if (error.message === 'LOGIN_FORM_ERROR') {
                alert('Credenciales incorrectas. Por favor, verifica tu email y contraseña.');
            } else {
                console.error(`Ocurrió un error: ${error.message}`);
                alert('Error al iniciar sesión. Por favor, intenta de nuevo.');
            }
        }
    }


    // Event Listeners
    if (register_form) {
        register_form.addEventListener('submit', (event) => {
            event.preventDefault();
            send_register_form();
        });
    }

    if (login_form) {
        login_form.addEventListener('submit', (event) => {
            console.log('DE PERDIDA PRROOOO')
            event.preventDefault();
            send_login_form();
        });
    }
});