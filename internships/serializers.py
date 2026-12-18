
from rest_framework import serializers
from .models import InternshipRequest


class StudentSerializer(serializers.ModelSerializer):

    role = serializers.SerializerMethodField()

    class Meta:
        model = InternshipRequest._meta.get_field('student').related_model

        fields = [
            'username',
            'email',
            'role',
        ]

    def get_role(self, obj):
        return list(obj.groups.values_list('name', flat=True))



class InternshipRequestSerializer(serializers.ModelSerializer):

    student = StudentSerializer(read_only=True)

    class Meta:
        model = InternshipRequest

        fields = [
            'id',
            'student',
            'company_name',
            'position',
            'start_date',
            'end_date',
            'status',
            'created_at',
        ]

        read_only_fields = [
            'id',
            'student',
            'status',
            'created_at',
        ]

        extra_kwargs = {
            'start_date': {'required': True},
            'end_date': {'required': True},
        }

    def validate(self, data):

        start_date = data.get(
            'start_date',
            self.instance.start_date if self.instance else None
        )

        end_date = data.get(
            'end_date',
            self.instance.end_date if self.instance else None
        )

        if start_date and end_date:
            if start_date >= end_date:
                raise serializers.ValidationError(
                    "Start date must be earlier than end date."
                )

        return data


    student = StudentSerializer(read_only=True)

    class Meta:
        model = InternshipRequest

        fields = [
            'id',
            'student',
            'company_name',
            'position',
            'start_date',
            'end_date',
            'status',
            'created_at',
        ]

        read_only_fields = [
            'id',
            'student',
            'status',
            'created_at',
        ]

        extra_kwargs = {
            'start_date': {'required': True},
            'end_date': {'required': True},
        }


        def validate(self, data):

            start_date = data.get(
                'start_date',
                self.instance.start_date if self.instance else None
            )

            end_date = data.get(
                'end_date',
                self.instance.end_date if self.instance else None
            )

            if start_date and end_date:
                if start_date >= end_date:
                    raise serializers.ValidationError(
                        "Start date must be earlier than end date."
                    )

            return data