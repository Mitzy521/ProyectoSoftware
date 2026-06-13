from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import engine, Base, SessionLocal
from schema import schema
from strawberry.fastapi import GraphQLRouter
from subscription import pubsub_instance

Base.metadata.create_all(bind=engine)
app = FastAPI(title="RetroVolt GraphQL Service")

app.add_middleware(
    CORSMiddleware, 
    allow_origins=["*"], 
    allow_credentials=True, 
    allow_methods=["*"], 
    allow_headers=["*"]
    )

async def get_context():
    
    db = SessionLocal()
    return {"pubsub": pubsub_instance, "db": db}

async def get_context_with_db():
    context = await get_context()
    try:
        yield context
    finally:
        context["db"].close()

graphql_app = GraphQLRouter(schema, context_getter=get_context_with_db)
app.include_router(graphql_app, prefix="/graphql")