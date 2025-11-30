   from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
   from django.urls import reverse_lazy
   from .models import Product, Cart
   from django.contrib.auth.mixins import LoginRequiredMixin
   from django.shortcuts import redirect

   class ProductListView(ListView):
       model = Product
       template_name = 'shop/product_list.html'

   class ProductDetailView(DetailView):
       model = Product
       template_name = 'shop/product_detail.html'

   class ProductCreateView(LoginRequiredMixin, CreateView):
       model = Product
       template_name = 'shop/product_form.html'
       fields = ['name', 'description', 'price', 'category']
       success_url = reverse_lazy('product-list')

   class ProductUpdateView(LoginRequiredMixin, UpdateView):
       model = Product
       template_name = 'shop/product_form.html'
       fields = ['name', 'description', 'price', 'category']
       success_url = reverse_lazy('product-list')

   class ProductDeleteView(LoginRequiredMixin, DeleteView):
       model = Product
       template_name = 'shop/product_confirm_delete.html'
       success_url = reverse_lazy('product-list')

   class CartView(LoginRequiredMixin, ListView):
       model = Cart
       template_name = 'shop/cart.html'

       def get_queryset(self):
           return Cart.objects.filter(user=self.request.user)

   class AddToCartView(LoginRequiredMixin, View):
       def post(self, request, product_id):
           product = Product.objects.get(id=product_id)
           cart, created = Cart.objects.get_or_create(user=request.user)
           cart.products.add(product)
           return redirect('cart')

   class CheckoutView(LoginRequiredMixin, View):
       def get(self, request):
           # Реализуйте логику оформления заказа здесь
           return render(request, 'shop/checkout.html')
   
