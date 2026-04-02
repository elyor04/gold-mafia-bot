from tortoise import fields, models


class BaseModel(models.Model):
    id = fields.BigIntField(primary_key=True)
    created_at = fields.DatetimeField(auto_now_add=True)
    updated_at = fields.DatetimeField(auto_now=True)

    class Meta:
        abstract = True


class User(BaseModel):
    telegram_id = fields.BigIntField(unique=True)
    full_name = fields.CharField(max_length=250)
    username = fields.CharField(max_length=100, null=True)

    memberships: fields.ReverseRelation["Member"]

    class Meta:
        table = "users"


class Group(BaseModel):
    telegram_id = fields.BigIntField(unique=True)
    title = fields.CharField(max_length=250)
    username = fields.CharField(max_length=100, null=True)

    members: fields.ReverseRelation["Member"]

    class Meta:
        table = "groups"


class Member(BaseModel):
    user = fields.ForeignKeyField("models.User", related_name="memberships")
    group = fields.ForeignKeyField("models.Group", related_name="members")

    message_count = fields.BigIntField(default=0)

    joined_at = fields.DatetimeField(null=True)
    left_at = fields.DatetimeField(null=True)

    class Meta:
        table = "members"
        unique_together = ("user_id", "group_id")
        indexes = [("user_id",), ("group_id",)]
