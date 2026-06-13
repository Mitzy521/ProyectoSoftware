- Proyecto RetroVolt

RetroVolt es una plataforma de gestión de soporte técnico especializada en una tienda basado en microservicios. El sistema permite registrar usuarios, gestionar tickets de soporte y visualizar el estado de las reparaciones a través de una interfaz moderna y eficiente.





- Arquitectura General

  El sistema está compuesto por una arquitectura de microservicios:

  - Frontend (React + Apollo Client): Aplicación de cliente que consume datos mediante GraphQL. Utiliza Apollo Client para gestionar el estado de la caché y realizar las peticiones a la API.

  - Servicio de Autenticación (FastAPI): Servicio independiente encargado de la seguridad (JWT), registro de usuarios y validación de credenciales.

  - Servicio de Datos (FastAPI + Strawberry): El núcleo de negocio. Expone una API GraphQL sobre una base de datos MySQL.

    - GraphQL Layer: Utiliza Strawberry para tipado estricto.
    - ORM: SQLAlchemy se encarga de la persistencia de datos en MySQL.
    - PubSub: Sistema básico de eventos para suscripciones en tiempo real.

  - Base de Datos (MySQL): Almacena la relación entre usuarios (técnicos/desarrolladores) y tickets





- Intrucciones para ejecutar con docker y react

Asegurase de tener instalado Docker Desktop

  1. Clonar el repositorio
    git clone <url del repositorio>

  2. Ejecutar los servicios
    docker-compose up --build

Ejecutar la interaz en desarrollo

  1. Navega a la carpeta del frontend: cd frontend

  2. Instala las dependencias: npm install

  3. Inicia el servidor: npm run dev

  4. Accede en: http://localhost:5173





- Acceso a las Aplicaciones

  - Frontend: http://localhost:5173
  - GraphQL API: http://localhost:8002/graphql





- Endpoints

Método              Endpoint                    Descripcion
-----Autenticación
POST               /auth/register              Registro de nuevos usuarios.
POST               /auth/login                 Login, retorna el token JWT y datos del usuario.
-----Usuarios
GET                /users                      Muetra todos los usuarios.
POST               /users                      Registro de un nuevo usuario.
GET                /users/{user_id}            Muestra el usuarios segun su id
-----Tickets
GET                /tickets                    Muetra todos los tickets
POST               /tickets                    Registo de un nuevo ticket
GET                /tickets/{ticket_id}        Muestra el ticket segun su id





Queries y Mutation Graphql: Strawberry

    Queries
    - Obtener usuarios y sus tickets
      query {
          users
          {
              id
              name
              area 
              tickets
              {
                  titulo
                  estado
              } 
          } 
      }

    - Usuarios por areas
    query {
      users {
        id
        name
        area
      }
    }



    Mutation
    - Crea un nuevo ticket
    mutation {
      createTicket(data: {
        titulo: "Vinilo rayado",
        descripcion: "Saltos en cara A",
        categoria: "Soporte",
        prioridad: "Alta",
        pedidoId: 101,
        clienteId: 1
      }
      )
      {
      id titulo
      }
    }

    - Crear un Uruario
    mutation {
      createUser(data: {
        id: 6,
        name: "Carlos Retro",
        email: "carlos@retrovolt.com",
        puesto: "Técnico Especialista",
        antiguedad: 3,
        area: "Restauración"
      }) {
        id
        name
      }
     }





- Usuarios de Prueba
    ID            Puesto
    1             Tecnico I
    2             Desarrollador
    3             Tecnico I
    4             Tecnico II
    5             Tecnico/desarrollador