import strawberry
from typing import Sequence
from graphql_types import UserType, TicketType
from resolvers import resolve_users, resolve_user, resolve_tickets
from mutations import Mutation
from subscription import Subscription

@strawberry.type
class Query:
    users: Sequence[UserType] = strawberry.field(resolver=resolve_users)
    user: UserType | None = strawberry.field(resolver=resolve_user)
    tickets: Sequence[TicketType] = strawberry.field(resolver=resolve_tickets)

schema = strawberry.Schema(
    query=Query,
    mutation=Mutation,
    subscription=Subscription
)