# Guía de Git para el Proyecto TECMAQHOR

Esta guía explica cómo gestionar el proyecto usando Git para desarrollo, actualizaciones y control de versiones.

## Estado Actual

✅ Repositorio Git inicializado
✅ Commit inicial realizado
✅ Archivos versionados y listos

## Configuración Inicial de Git (Solo la primera vez)

Si Git te pide configurar tu identidad, ejecuta:

```bash
git config --global user.name "Tu Nombre"
git config --global user.email "tu.email@ejemplo.com"
```

## Comandos Git Básicos

### Ver Estado del Repositorio
```bash
git status
```

### Ver Historial de Commits
```bash
git log --oneline
git log --graph --oneline --all  # Con gráfico visual
```

### Añadir Cambios
```bash
# Añadir archivos específicos
git add archivo.py

# Añadir todos los cambios
git add .

# Añadir solo archivos modificados (no nuevos)
git add -u
```

### Hacer Commit
```bash
# Commit con mensaje corto
git commit -m "Descripción breve del cambio"

# Commit con mensaje detallado
git commit -m "Título del cambio

Descripción más detallada de lo que se ha modificado:
- Cambio 1
- Cambio 2
- Cambio 3"
```

### Ver Diferencias
```bash
# Ver cambios no añadidos
git diff

# Ver cambios añadidos (staged)
git diff --staged

# Ver cambios de un commit específico
git show <commit-hash>
```

## Trabajar con Ramas (Branches)

### Crear y Cambiar de Rama
```bash
# Crear nueva rama
git branch nombre-rama

# Cambiar a una rama
git checkout nombre-rama

# Crear y cambiar en un solo comando
git checkout -b nombre-rama

# Ver todas las ramas
git branch -a
```

### Fusionar Ramas
```bash
# Cambiar a la rama principal
git checkout main

# Fusionar otra rama
git merge nombre-rama
```

## Trabajar con Repositorio Remoto

### Añadir Repositorio Remoto

Si tienes un repositorio en GitHub, GitLab, Bitbucket, etc.:

```bash
# Añadir remoto (reemplaza URL con tu repositorio)
git remote add origin https://github.com/tu-usuario/tecmaqhor-control.git

# O con SSH
git remote add origin git@github.com:tu-usuario/tecmaqhor-control.git

# Ver remotos configurados
git remote -v
```

### Subir Cambios al Remoto

```bash
# Primera vez (crear rama main en remoto)
git push -u origin main

# Subidas posteriores
git push

# Subir rama específica
git push origin nombre-rama
```

### Descargar Cambios del Remoto

```bash
# Descargar cambios sin fusionar
git fetch origin

# Descargar y fusionar cambios
git pull origin main

# O simplemente
git pull
```

## Flujo de Trabajo Recomendado

### Para Desarrollo Diario

1. **Verificar estado actual**
   ```bash
   git status
   ```

2. **Crear rama para nueva funcionalidad**
   ```bash
   git checkout -b feature/nueva-funcionalidad
   ```

3. **Hacer cambios y commits**
   ```bash
   git add .
   git commit -m "Añadir nueva funcionalidad X"
   ```

4. **Fusionar a main cuando esté listo**
   ```bash
   git checkout main
   git merge feature/nueva-funcionalidad
   git push
   ```

### Para Correcciones Urgentes

```bash
# Crear rama de hotfix
git checkout -b hotfix/correccion-critica

# Hacer corrección y commit
git add .
git commit -m "Corregir problema crítico"

# Fusionar y subir
git checkout main
git merge hotfix/correccion-critica
git push
```

## Deshacer Cambios

### Descartar Cambios Locales (CUIDADO)
```bash
# Descartar cambios en archivo específico
git checkout -- archivo.py

# Descartar todos los cambios no añadidos
git checkout -- .
```

### Deshacer Último Commit (mantener cambios)
```bash
git reset --soft HEAD~1
```

### Deshacer Último Commit (descartar cambios)
```bash
git reset --hard HEAD~1  # CUIDADO: pierdes los cambios
```

## Etiquetas (Tags) para Versiones

```bash
# Crear etiqueta para versión
git tag -a v1.0.0 -m "Versión 1.0.0 - Release inicial"

# Ver etiquetas
git tag

# Subir etiquetas al remoto
git push origin v1.0.0

# Subir todas las etiquetas
git push origin --tags
```

## Ignorar Archivos

Los archivos que NO deben versionarse están en `.gitignore`:
- Archivos `.env` (configuración local)
- Directorio `venv/` (entorno virtual)
- Archivos `*.log` (logs)
- Archivos `__pycache__/` (Python cache)

## Comandos Útiles Adicionales

### Ver Quién Hizo Qué
```bash
# Ver autor de cada línea
git blame archivo.py

# Ver historial de un archivo
git log --follow archivo.py
```

### Buscar en el Historial
```bash
# Buscar texto en commits
git log --grep="texto a buscar"

# Buscar texto en código
git log -S "texto a buscar"
```

### Limpiar Archivos No Rastreados
```bash
# Ver qué se eliminaría
git clean -n

# Eliminar archivos no rastreados
git clean -f
```

## Resolver Conflictos

Si hay conflictos al hacer merge:

1. Git marcará los archivos con conflictos
2. Abre los archivos y busca las marcas `<<<<<<<`, `=======`, `>>>>>>>`
3. Edita manualmente para resolver el conflicto
4. Añade los archivos resueltos: `git add archivo.py`
5. Completa el merge: `git commit`

## Ejemplo de Flujo Completo

```bash
# 1. Actualizar desde remoto
git pull

# 2. Crear rama para nueva feature
git checkout -b feature/modbus-mejoras

# 3. Hacer cambios...
# ... editar archivos ...

# 4. Ver cambios
git status
git diff

# 5. Añadir y commitear
git add .
git commit -m "Mejorar lectura Modbus con reintentos"

# 6. Subir rama al remoto
git push -u origin feature/modbus-mejoras

# 7. En GitHub/GitLab: crear Pull Request

# 8. Después de revisión, fusionar a main
git checkout main
git pull
git merge feature/modbus-mejoras
git push

# 9. Eliminar rama local (opcional)
git branch -d feature/modbus-mejoras
```

## Recursos Adicionales

- [Documentación oficial de Git](https://git-scm.com/doc)
- [GitHub Guides](https://guides.github.com/)
- [GitLab Flow](https://docs.gitlab.com/ee/topics/gitlab_flow.html)

## Notas Importantes

⚠️ **NUNCA** hagas commit de:
- Archivos `.env` con credenciales reales
- Archivos de log grandes
- Archivos temporales o de cache

✅ **SIEMPRE** haz commit de:
- Cambios en código fuente
- Cambios en configuración (usando `.env.example`)
- Documentación actualizada
- Cambios en dependencias (`requirements.txt`)
