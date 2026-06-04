from rest_framework import serializers
from .models import Appointment
from doctors.models import Doctor

class AppointmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Appointment
        fields = '__all__'

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        # Return doctor name string instead of ID in GET requests
        rep['doctor'] = instance.doctor.name
        # Map snake_case admission_date to camelCase admissionDate for frontend JS
        rep['admissionDate'] = instance.admission_date
        # Format database integer ID as PT-XXXX string identifier
        rep['id'] = f"PT-{1000 + instance.id}"
        # Map patient details to match frontend key expectations
        rep['name'] = instance.patient_name
        rep['age'] = instance.patient_age
        rep['gender'] = instance.patient_gender
        return rep
