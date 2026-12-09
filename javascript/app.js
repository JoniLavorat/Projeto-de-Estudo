function calcularDigito(base, pesoInicial) {
            let soma = 0;
            for (let i = 0; i < base.length; i++) {
                soma += Number(base[i]) * (pesoInicial - i);
            }
            const resto = (soma * 10) % 11;
            return resto > 9 ? 0 : resto;
        }

        function somenteDigitos(valor) {
            return valor.replace(/\D/g, "");
        }

        function validarCPF(valor) {
            const cpf = somenteDigitos(valor);

            if (cpf.length !== 11 || /^([0-9])\1{10}$/.test(cpf)) {
                return false;
            }

            const noveDigitos = cpf.slice(0, 9);
            const primeiro = calcularDigito(noveDigitos, 10);
            const dezDigitos = noveDigitos + String(primeiro);
            const segundo = calcularDigito(dezDigitos, 11);

            return cpf === dezDigitos + String(segundo);
        }

        function gerarCPF() {
            let base = "";
            for (let i = 0; i < 9; i++) {
                base += Math.floor(Math.random() * 10);
            }

            const primeiro = calcularDigito(base, 10);
            const dezDigitos = base + String(primeiro);
            const segundo = calcularDigito(dezDigitos, 11);
            const cpf = dezDigitos + String(segundo);

            return cpf.replace(/(\d{3})(\d{3})(\d{3})(\d{2})/, "$1.$2.$3-$4");
        }

        document.getElementById("gerar").addEventListener("click", () => {
            const cpf = gerarCPF();
            document.getElementById("resultado").textContent =
                "CPF de teste: " + cpf;
            document.getElementById("cpfUsuario").value = cpf;
        });

        document.getElementById("formulario").addEventListener("submit", (event) => {
            event.preventDefault();
            const valor = document.getElementById("cpfUsuario").value;
            const resultado = document.getElementById("resultado");

            resultado.textContent = validarCPF(valor)
                ? "Os dígitos verificadores são matematicamente consistentes."
                : "CPF inválido: confira os números informados.";
        });
