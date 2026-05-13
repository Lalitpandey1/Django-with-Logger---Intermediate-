import logging
from django.shortcuts import get_list_or_404, get_object_or_404
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Product, Inventory
from rest_framework import status
from .serializer import ProductSerializer, InventorySerializer,InventoryReadSerializer

# Create your views here.
# Create product

logger = logging.getLogger(__name__)

class ProductCreateView(APIView):
    def post(self,request):
        logger.info(f"Product create API called | SKU: {request.data.get('sku')}")
        try:
            serializer = ProductSerializer(data = request.data)
            serializer.is_valid(raise_exception= True)
            product = serializer.save()
            logger.info(f"Product created successfully | SKU: {product.id}")
        except Exception as e:
            logger.exception(f"Error creating product: {str(e)}")
            raise e
        return Response(serializer.data, status = status.HTTP_201_CREATED)

# Inventory Create
class InventoryCreateAPIView(APIView):
    def get(self,request):
        logger.info("Inventory list API called")
        try:
            inventory = get_list_or_404(Inventory)
            serializer = InventoryReadSerializer(inventory, many=True)
        except Exception as e:
            logger.exception(f"Error fetching inventory: {str(e)}")
            raise 
        return Response(serializer.data)
    

    def post(self,request):
        logger.info(f"Inventory create API called | Product ID: {request.data.get('product')}")
        try:
            serializer = InventorySerializer(data = request.data)
            serializer.is_valid(raise_exception = True)
            inventory = serializer.save()
            logger.info(f"Inventory created | Product: {inventory.product.id}, Quantity: {inventory.quantity}")
        except Exception as e:
            logger.exception(f"Error creating inventory: {str(e)}")
            raise 
        return Response(serializer.data,status = status.HTTP_201_CREATED)
# class InventoryCreateView(APIView)

class InventoryUpdateView(APIView):
    def patch(self, request, pk):
        logger.info(f"Inventory update API called | ID: {pk}")
        try:
            inventory = get_object_or_404(Inventory, id=pk)
            old_quantity = inventory.quantity
            serializer = InventorySerializer(
                inventory,
                data=request.data,
                partial=True
            )
            serializer.is_valid(raise_exception=True)
            serializer.save()
            new_quantity = serializer.instance.quantity
            logger.info(f"Inventory updated successfully | ID: {pk} | Old: {old_quantity} | New Quantity: {new_quantity}")

        except Exception as e:
            logger.exception(f"Error updating inventory: {str(e)}")
            raise 

        return Response(serializer.data)



# Inventory Update (important for logging later)
# class InventoryUpdateView(APIView):
