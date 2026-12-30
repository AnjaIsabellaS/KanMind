from rest_framework import serializers
from auth_app.api.serializers import UserSerializer
from tasks_app.models import Comment, Task
from auth_app.models import User


class BoardTaskSerializer(serializers.ModelSerializer):
    assignee = UserSerializer(read_only=True)
    reviewer = UserSerializer(read_only=True)
    comments_count = serializers.SerializerMethodField()

    class Meta:
        model = Task
        fields = [
            'id',
            'title',
            'description',
            'status',
            'priority',
            'assignee',
            'reviewer',
            'due_date',
            'comments_count',
        ]

    def get_comments_count(self, obj):
        return obj.comments.count()


class TaskSerializer(BoardTaskSerializer):
    assignee_id = serializers.PrimaryKeyRelatedField(
        source='assignee', queryset=User.objects.all(),
        write_only=True, required=False, allow_null=True,
    )
    reviewer_id = serializers.PrimaryKeyRelatedField(
        source='reviewer', queryset=User.objects.all(),
        write_only=True, required=False, allow_null=True,
    )

    class Meta(BoardTaskSerializer.Meta):
        fields = [
            'id',
            'board',
            'title',
            'description',
            'status',
            'priority',
            'assignee',
            'reviewer',
            'assignee_id',
            'reviewer_id',
            'due_date',
            'comments_count',
        ]

    def validate(self, attrs):
        if self.instance:
            board = self.instance.board
        else:
            board = attrs['board']
        allowed_users = list(board.members.all()) + [board.owner]
        assignee = attrs.get('assignee')
        reviewer = attrs.get('reviewer')

        if assignee and assignee not in allowed_users:
            raise serializers.ValidationError({'assignee_id': 'User must be a member of the board.'})
        if reviewer and reviewer not in allowed_users:
            raise serializers.ValidationError({'reviewer_id': 'User must be a member of the board.'})
        return attrs


class TaskUpdateSerializer(TaskSerializer):

    class Meta(TaskSerializer.Meta):
        fields = [
            'id',
            'title',
            'description',
            'status',
            'priority',
            'assignee',
            'reviewer',
            'assignee_id',
            'reviewer_id',
            'due_date',
        ]

    def validate(self, attrs):
        if 'board' in self.initial_data:
            raise serializers.ValidationError({'board': 'Changing the board is not allowed.'})
        return super().validate(attrs)


class CommentSerializer(serializers.ModelSerializer):
    author = serializers.CharField(source='author.fullname', read_only=True)

    class Meta:
        model = Comment
        fields = ['id', 'created_at', 'author', 'content']