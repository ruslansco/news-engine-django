from rest_framework import serializers

class SourceSerializer(serializers.Serializer):
    source_id = serializers.PrimaryKeyRelatedField(many=True, read_only=True)
    source_name = serializers.CharField()
    created_at = serializers.DateTimeField()
    updated_at = serializers.DateTimeField()

class ArticleSerializer(serializers.Serializer):
    article_id = serializers.PrimaryKeyRelatedField(many=True, read_only=True)
    title = serializers.CharField()
    summary = serializers.CharField()
    content = serializers.CharField()
    score = serializers.FloatField()
    image = serializers.CharField()
    created_at = serializers.DateTimeField()
    updated_at = serializers.DateTimeField()
