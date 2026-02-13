# Añadir Clave SSH a GitHub

Tu clave SSH pública ha sido generada. Ahora necesitas añadirla a tu cuenta de GitHub.

## Tu Clave SSH Pública

```
ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIIOR7Jn+oJT6tL0DW2SmcvT+TP66qEz+ozXDY1+Cg1Jt jlopez@cosigein.es
```

## Pasos para Añadirla en GitHub

1. **Copia la clave SSH pública** (está arriba)

2. **Ve a GitHub**:
   - Abre https://github.com/settings/ssh/new
   - O ve a: GitHub → Tu perfil (arriba derecha) → Settings → SSH and GPG keys → New SSH key

3. **Completa el formulario**:
   - **Title**: `MacBook Jose Lopez` (o el nombre que prefieras)
   - **Key**: Pega la clave SSH pública completa (la que empieza con `ssh-ed25519`)
   - Haz clic en **"Add SSH key"**

4. **Confirma** con tu contraseña de GitHub si te la pide

## Verificar que Funciona

Una vez añadida la clave, ejecuta:

```bash
ssh -T git@github.com
```

Deberías ver un mensaje como: "Hi jlopez-cell! You've successfully authenticated..."

## Después de Añadir la Clave

Una vez añadida la clave SSH en GitHub, avísame y subiré el código al repositorio.
