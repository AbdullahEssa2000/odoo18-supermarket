# -*- coding: utf-8 -*-
# from odoo import http


# class MySupermarket(http.Controller):
#     @http.route('/my_supermarket/my_supermarket', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/my_supermarket/my_supermarket/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('my_supermarket.listing', {
#             'root': '/my_supermarket/my_supermarket',
#             'objects': http.request.env['my_supermarket.my_supermarket'].search([]),
#         })

#     @http.route('/my_supermarket/my_supermarket/objects/<model("my_supermarket.my_supermarket"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('my_supermarket.object', {
#             'object': obj
#         })

