# Simulador Educativo de SNMP

## Introducción

Este proyecto es una simulación del protocolo SNMP (Simple Network Management Protocol) desarrollada en Python.

La finalidad del proyecto es representar de manera didáctica cómo funciona sobre SNMP, esto incluye:

* la arquitectura administrador-agente,
* el uso de MIBs,
* las operaciones principales del protocolo,
* la estructura de mensajes,
* las diferencias entre SNMPv1/v2c y SNMPv3,
* y los problemas de seguridad presentes en las versiones antiguas.

---

# Objetivos del proyecto

El simulador busca replicar:

* Comunicacion entre NMS y dispositivos,
* funcionamieto de agentes SNMP,
* funcionamiento una MIB,
* cómo se utilizan los OIDs,
* cómo se construyen mensajes SNMP,
* cómo funcionan GET, SET, TRAP, INFORM, etc,
* mejoras de seguridad incorporadas por SNMPv3.

---

# Arquitectura del proyecto

El sistema representa el modelo Manager-Agent utilizado por SNMP.

## Componentes principales

### SNMP Manager (NMS)

El Manager es el sistema encargado de administrar y monitorear la red.

Funciones:

* enviar solicitudes,
* consultar información,
* modificar valores,
* recibir traps,
* centralizar el monitoreo.

Archivo:

```txt
manager.py
```

---

### SNMP Agent

El Agent representa el software que se ejecuta dentro del dispositivo administrado.

Funciones:

* responder consultas,
* acceder a la MIB,
* enviar traps,
* validar permisos,
* procesar operaciones SNMP.

Archivo:

```txt
agent.py
```

---

### Dispositivo administrado

Representa equipos de red simulados.

Ejemplos:

* routers,
* switches,
* PCs,
* dispositivos IoT.

Cada dispositivo posee:

* una IP,
* un hostname,
* un tipo,
* y una MIB propia.

Archivo:

```txt
device.py
```

---

### MIB (Management Information Base)

La MIB almacena los objetos administrables del dispositivo.

Cada objeto contiene:

* OID,
* nombre,
* tipo,
* permisos,
* valor.

Archivo:

```txt
mib.py
```

---

### VarBind

Representa una variable SNMP individual.

Contiene:

* OID,
* nombre,
* tipo de dato,
* acceso,
* valor.

Archivo:

```txt
varbind.py
```

---

### Mensajes SNMP

Representan la estructura general de mensajes del protocolo.

Se dividen en:

* mensaje SNMP,
* PDU,
* variable bindings.

Archivo:

```txt
message.py
```

---

### Simulación de ataques

Contiene ejemplos educativos de problemas de seguridad en SNMP.

Incluye:

* sniffing,
* masquerade,
* modificaciones no autorizadas.

Archivo:

```txt
attacks.py
```

---

# Estructura de archivos

```txt
snmp_simulator/
│
├── main.py
├── manager.py
├── agent.py
├── message.py
├── mib.py
├── varbind.py
├── device.py
├── attacks.py
├── demo_data.py
└── utils.py
```

---

# Explicación de cada archivo

## main.py

Archivo principal del programa.

Funciones:

* iniciar el simulador,
* mostrar el menú,
* permitir interacción por terminal,
* ejecutar operaciones SNMP.

Desde este archivo se realizan:

* GET,
* GETNEXT,
* GETBULK,
* SET,
* TRAP,
* INFORM,
* simulaciones de ataques.

---

## manager.py

Implementa el SNMP Manager.

Responsabilidades:

* generar Request IDs,
* enviar solicitudes,
* recibir respuestas,
* mostrar mensajes SNMP,
* controlar operaciones.

---

## agent.py

Implementa el comportamiento del Agent.

Responsabilidades:

* validar acceso,
* consultar MIB,
* responder requests,
* modificar objetos,
* enviar traps,
* enviar informs.

También representa:

* diferencias entre SNMPv2c y SNMPv3,
* autenticación,
* permisos.

---

## message.py

Modela los mensajes SNMP.

Contiene:

* clase SNMPMessage,
* clase SNMPPDU.

Representa:

* versión,
* credenciales,
* tipo de operación,
* request ID,
* errores,
* varbinds.

---

## mib.py

Implementa la MIB simplificada.

Funciones:

* agregar objetos,
* buscar OIDs,
* recorrer objetos,
* realizar GETNEXT,
* realizar GETBULK,
* modificar valores.

---

## varbind.py

Representa objetos individuales de la MIB.

Cada VarBind posee:

* OID,
* nombre,
* tipo,
* permisos,
* valor.

Ejemplo:

```python
VarBind(
    "1.3.6.1.2.1.1.5.0",
    "sysName",
    "STRING",
    "READ_WRITE",
    "Router-01"
)
```

---

## device.py

Representa dispositivos de red.

Cada dispositivo contiene:

* información general,
* tipo de host,
* dirección IP,
* MIB propia.

---

## attacks.py

Simula problemas de seguridad de SNMPv1/v2c.

Incluye:

* captura de community strings,
* ataques de masquerade,
* modificaciones no autorizadas.

Su objetivo es mostrar:

* por qué SNMPv1/v2c son inseguros,
* y por qué SNMPv3 incorpora autenticación y privacidad.

---

## demo_data.py

Contiene dispositivos de ejemplo.

Actualmente incluye:

* routers,
* switches.

Cada dispositivo posee:

* objetos SNMP,
* OIDs,
* datos simulados.

---

# Funcionamiento general

## Flujo básico

1. El Manager envía una solicitud.
2. El Agent valida acceso.
3. El Agent consulta la MIB.
4. El Agent genera una respuesta.
5. El Manager muestra el mensaje SNMP.

---

# Operaciones implementadas

## GET

Solicita un objeto específico mediante un OID.

Ejemplo:

```txt
Consultar sysName
```

---

## GETNEXT

Obtiene el siguiente objeto de la MIB.

Permite recorrer tablas y estructuras jerárquicas.

---

## GETBULK

Obtiene múltiples objetos en una sola solicitud.

Representa la mejora incorporada en SNMPv2.

---

## SET

Permite modificar valores de objetos con permisos de escritura.

Ejemplo:

* cambiar hostname,
* desactivar interfaz.

---

## TRAP

Mensaje enviado automáticamente por el Agent.

Representa eventos importantes:

* caída de interfaz,
* alertas,
* errores.

---

## INFORM

Similar a TRAP pero requiere confirmación del Manager.

---

# Versiones SNMP representadas

## SNMPv1 / SNMPv2c

Utilizan:

* Community Strings.

Problemas representados:

* transmisión sin cifrado,
* sniffing,
* acceso no autorizado,
* masquerade.

---

## SNMPv3

Representa:

* autenticación,
* usuarios,
* privacidad,
* integridad,
* niveles de seguridad.

NO implementa cifrado real.

La implementación es conceptual y educativa.

---

# Ejemplos de ataques simulados

## Sniffing

Captura de community strings transmitidas sin protección.

---

## Unauthorized SET

Modificación remota de valores críticos.

---

## Masquerade

Un host se hace pasar por el Manager utilizando credenciales robadas.

---

# Cómo ejecutar el proyecto

## Requisitos

Python 3.x

---

## Ejecución

Desde terminal:

```bash
python main.py
```

---
