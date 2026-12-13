from django.contrib.contenttypes.models import ContentType

from .models import Action


def get_user_actions(user):
    following_ids = user.following.values_list(
        'id',
        flat=True
    )

    actions = Action.objects.filter(
        user_id__in=following_ids
    ).select_related(
        'user',
        'target_ct'
    )

    return actions