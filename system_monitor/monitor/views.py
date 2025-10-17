from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import SystemInfo
from .serializers import SystemInfoSerializer
from django.shortcuts import render
from .models import SystemInfo
from collections import Counter
from datetime import datetime, timedelta
import json

@api_view(['POST'])
def report_system(request):
    serializer = SystemInfoSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({"message": "System info saved successfully"}, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
def list_systems(request):
    systems = SystemInfo.objects.all()
    serializer = SystemInfoSerializer(systems, many=True)
    return Response(serializer.data)




def dashboard(request):
    queryset = SystemInfo.objects.all()

    # Filters   
    country = request.GET.get('country')
    state = request.GET.get('state')
    city = request.GET.get('city')
    device_type = request.GET.get('device_type')

    if country:
        queryset = queryset.filter(country__iexact=country)
    if state:
        queryset = queryset.filter(state__iexact=state)
    if city:
        queryset = queryset.filter(city__iexact=city)
    if device_type:
        queryset = queryset.filter(device_type__iexact=device_type)

    # Count logic
    total_systems = queryset.count()
    desktop_count = queryset.filter(device_type='desktop').count()
    laptop_count = queryset.filter(device_type='laptop').count()

    # Line Chart: Active vs Inactive over last 5 days
    date_labels = []
    active_counts = []
    inactive_counts = []

    for i in range(5):
        day = datetime.now().date() - timedelta(days=i)
        date_labels.append(day.strftime('%b %d'))
        # active = queryset.filter(last_reported__date=day, is_active=True).count()
        # inactive = queryset.filter(last_reported__date=day, is_active=False).count()
        active = queryset.filter(last_updated__date=day, status='active').count()
        inactive = queryset.filter(last_updated__date=day, status='inactive').count()

        active_counts.append(active)
        inactive_counts.append(inactive)

    # Pie Chart: RAM usage distribution
    ram_values = [s.ram for s in queryset]
    ram_counts = Counter(ram_values)

    context = {
        'total_systems': total_systems,
        'desktop_count': desktop_count,
        'laptop_count': laptop_count,
        'line_labels': json.dumps(date_labels),
        'line_active': json.dumps(active_counts),
        'line_inactive': json.dumps(inactive_counts),
        'pie_labels': json.dumps(list(ram_counts.keys())),
        'pie_values': json.dumps(list(ram_counts.values())),
    }

    return render(request, 'monitor/dashboard.html', context)

    
    