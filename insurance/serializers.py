from rest_framework import serializers
from .models import FirePolicy, MarineCoverNote, FireEndorsement


# ==============================
# 🔥 FIRE POLICY SERIALIZER
# ==============================
class FirePolicySerializer(serializers.ModelSerializer):

    class Meta:
        model = FirePolicy
        fields = "__all__"
        read_only_fields = (
            "net_premium",
            "stamp_duty",
            "vat_amount",
            "total_premium",
        )

    def validate_total_sum_insured(self, value):
        if value is None or value <= 0:
            raise serializers.ValidationError("Must be greater than 0")
        return value

    def validate_risk_rate(self, value):
        if value < 0:
            raise serializers.ValidationError("Risk rate cannot be negative")
        return value


# ==============================
# 🚢 MARINE COVER NOTE SERIALIZER
# ==============================
class MarineCoverNoteSerializer(serializers.ModelSerializer):

    class Meta:
        model = MarineCoverNote
        fields = "__all__"
        read_only_fields = (
            "total_sum_insured",
            "net_premium",
            "stamp_duty",
            "total_premium",
        )

    def validate_insured_amount(self, value):
        if value is None or value <= 0:
            raise serializers.ValidationError("Must be greater than 0")
        return value

    def validate(self, data):
        voyage_from = data.get("voyage_from")
        voyage_to = data.get("voyage_to")

        if voyage_from and voyage_to:
            if voyage_from.strip().lower() == voyage_to.strip().lower():
                raise serializers.ValidationError({
                    "voyage_to": "From and To cannot be same"
                })

        return data


# ==============================
# 🔥 FIRE ENDORSEMENT SERIALIZER (UPGRADED)
# ==============================
class FireEndorsementSerializer(serializers.ModelSerializer):

    # 👁 Readable fields (API friendly)
    policy_no = serializers.CharField(source="fire.policy_no", read_only=True)
    insured_name = serializers.CharField(source="fire.insured_name", read_only=True)

    class Meta:
        model = FireEndorsement
        fields = "__all__"
        read_only_fields = (
            "endorsement_no",
            "additional_premium",
            "old_sum_insured",
        )

    # =========================
    # 🔍 FIELD VALIDATION
    # =========================
    def validate_new_sum_insured(self, value):
        if value is None or value <= 0:
            raise serializers.ValidationError("Must be greater than 0")
        return value

    def validate_risk_rate(self, value):
        if value < 0:
            raise serializers.ValidationError("Risk rate cannot be negative")
        return value

    # =========================
    # 🧠 OBJECT VALIDATION
    # =========================
    def validate(self, data):

        firepolicy = data.get("fire") or getattr(self.instance, "fire", None)
        endorsement_type = data.get("endorsement_type") or getattr(self.instance, "endorsement_type", None)
        new_value = data.get("new_sum_insured")

        if not firepolicy:
            raise serializers.ValidationError("fire policy is required.")

        old_value = firepolicy.total_sum_insured

        if new_value is None:
            raise serializers.ValidationError({
                "new_sum_insured": "This field is required."
            })

        # 🔥 Business Logic (Important)
        if endorsement_type == "ADDITIONAL":
            if new_value <= old_value:
                raise serializers.ValidationError({
                    "new_sum_insured": "Must be greater than existing sum insured."
                })

        elif endorsement_type == "CANCELLATION":
            if new_value >= old_value:
                raise serializers.ValidationError({
                    "new_sum_insured": "Must be lower than existing sum insured."
                })

        elif endorsement_type == "CORRECTION":
            if new_value == old_value:
                raise serializers.ValidationError({
                    "new_sum_insured": "No change detected."
                })

        return data

    # =========================
    # 💾 CREATE
    # =========================
    def create(self, validated_data):
        instance = FireEndorsement.objects.create(**validated_data)

        # 🔁 Update policy
        if instance.firepolicy and instance.new_sum_insured:
            policy = instance.firepolicy
            policy.total_sum_insured = instance.new_sum_insured
            policy.save()

        return instance

    # =========================
    # ✏️ UPDATE
    # =========================
    def update(self, instance, validated_data):

        for attr, value in validated_data.items():
            setattr(instance, attr, value)

        instance.save()

        # 🔁 Sync policy again
        if instance.firepolicy and instance.new_sum_insured:
            policy = instance.firepolicy
            policy.total_sum_insured = instance.new_sum_insured
            policy.save()

        return instance