# Configurar Repositorio Remoto

Este documento te guía para subir tu proyecto a un repositorio remoto (GitHub, GitLab, Bitbucket, etc.).

## Opción 1: GitHub (Recomendado)

### Paso 1: Crear Repositorio en GitHub

1. Ve a [GitHub](https://github.com) e inicia sesión
2. Haz clic en el botón "+" (arriba derecha) → "New repository"
3. Nombre del repositorio: `tecmaqhor-control` (o el que prefieras)
4. Descripción: "Sistema de control inteligente para cámaras de fermentación TECMAQHOR"
5. Elige **privado** o **público** según necesites
6. **NO** marques "Initialize with README" (ya tenemos uno)
7. Haz clic en "Create repository"

### Paso 2: Conectar Repositorio Local con GitHub

```bash
# Añadir remoto (reemplaza TU-USUARIO con tu usuario de GitHub)
git remote add origin https://github.com/TU-USUARIO/tecmaqhor-control.git

# Verificar que se añadió correctamente
git remote -v
```

### Paso 3: Subir Código

```bash
# Subir código a GitHub (primera vez)
git push -u origin main

# En subidas posteriores, solo necesitas:
git push
```

## Opción 2: GitLab

### Paso 1: Crear Repositorio en GitLab

1. Ve a [GitLab](https://gitlab.com) e inicia sesión
2. Haz clic en "New project" → "Create blank project"
3. Nombre del proyecto: `tecmaqhor-control`
4. Visibilidad: Privado o Público
5. Haz clic en "Create project"

### Paso 2: Conectar y Subir

```bash
# Añadir remoto
git remote add origin https://gitlab.com/TU-USUARIO/tecmaqhor-control.git

# Subir código
git push -u origin main
```

## Opción 3: Bitbucket

### Paso 1: Crear Repositorio en Bitbucket

1. Ve a [Bitbucket](https://bitbucket.org) e inicia sesión
2. Haz clic en "Create" → "Repository"
3. Nombre: `tecmaqhor-control`
4. Privacidad: Privado o Público
5. Haz clic en "Create repository"

### Paso 2: Conectar y Subir

```bash
# Añadir remoto
git remote add origin https://bitbucket.org/TU-USUARIO/tecmaqhor-control.git

# Subir código
git push -u origin main
```

## Opción 4: Repositorio Local en Red (Sin Servicio Cloud)

Si prefieres un servidor Git propio en tu red local:

```bash
# En el servidor Git
git init --bare /ruta/al/repositorio/tecmaqhor-control.git

# En tu máquina local
git remote add origin usuario@servidor:/ruta/al/repositorio/tecmaqhor-control.git
git push -u origin main
```

## Autenticación

### HTTPS (Más Fácil)

Si usas HTTPS, Git te pedirá usuario y contraseña. Para GitHub, necesitarás un **Personal Access Token** en lugar de tu contraseña:

1. GitHub → Settings → Developer settings → Personal access tokens → Tokens (classic)
2. Generate new token → Selecciona permisos `repo`
3. Copia el token y úsalo como contraseña

### SSH (Más Seguro)

Para usar SSH, necesitas configurar claves SSH:

```bash
# Generar clave SSH (si no tienes una)
ssh-keygen -t ed25519 -C "tu.email@ejemplo.com"

# Copiar clave pública
cat ~/.ssh/id_ed25519.pub

# Añadir esta clave en GitHub/GitLab/Bitbucket:
# GitHub: Settings → SSH and GPG keys → New SSH key
# GitLab: Preferences → SSH Keys → Add SSH Key
# Bitbucket: Personal settings → SSH keys → Add key
```

Luego usa la URL SSH:
```bash
git remote set-url origin git@github.com:TU-USUARIO/tecmaqhor-control.git
```

## Verificar Configuración

```bash
# Ver remotos configurados
git remote -v

# Ver información del remoto
git remote show origin
```

## Comandos Útiles

### Cambiar URL del Remoto

```bash
# Ver URL actual
git remote get-url origin

# Cambiar URL
git remote set-url origin NUEVA-URL
```

### Eliminar Remoto

```bash
git remote remove origin
```

### Subir Rama Específica

```bash
git push origin nombre-rama
```

### Subir Todas las Ramas

```bash
git push --all origin
```

### Subir Etiquetas

```bash
git push --tags origin
```

## Solución de Problemas

### Error: "remote origin already exists"

```bash
# Ver remotos actuales
git remote -v

# Eliminar y volver a añadir
git remote remove origin
git remote add origin NUEVA-URL
```

### Error: "failed to push some refs"

```bash
# Primero descarga cambios del remoto
git pull origin main --allow-unrelated-histories

# Luego sube tus cambios
git push -u origin main
```

### Error de Autenticación

- Verifica que tu usuario/contraseña sean correctos
- Si usas GitHub, usa Personal Access Token en lugar de contraseña
- Si usas SSH, verifica que tu clave esté añadida al servicio

## Siguiente Paso

Una vez configurado el remoto, puedes:

1. **Colaborar**: Invitar a otros desarrolladores al repositorio
2. **CI/CD**: Configurar integración continua (GitHub Actions, GitLab CI)
3. **Issues**: Usar el sistema de issues para gestionar tareas
4. **Releases**: Crear releases etiquetadas para versiones

## Recursos

- [GitHub Docs](https://docs.github.com/)
- [GitLab Docs](https://docs.gitlab.com/)
- [Bitbucket Docs](https://support.atlassian.com/bitbucket-cloud/)
