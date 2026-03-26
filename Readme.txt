admin/
restaurant/ [name='index']
restaurant/ menu/ [name='menu-list-create']
restaurant/ menu/<int:pk>/ [name='menu-detail']
restaurant/ api-auth/
restaurant/ booking/ ^tables/$ [name='booking-list']
restaurant/ booking/ ^tables\.(?P<format>[a-z0-9]+)/?$ [name='booking-list']
restaurant/ booking/ ^tables/(?P<pk>[^/.]+)/$ [name='booking-detail']
restaurant/ booking/ ^tables/(?P<pk>[^/.]+)\.(?P<format>[a-z0-9]+)/?$ [name='booking-detail']
restaurant/ booking/ [name='api-root']
restaurant/ booking/ <drf_format_suffix:format> [name='api-root']
restaurant/ api-token-auth/
auth/
auth/