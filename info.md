200     success

201     created

400     request not valid

401     auth

403     permission

404     not found

405     method not allowd(get, post)

500     server side error



Client
  |
  | HTTP GET /api/v1/services/
  |
  v
Django URL Router
  |
  v
ServicesListAPIView
  |
  v
ServiceOffering.objects.filter(...)
  |
  v
ServiceOfferingSerializer(..., many=True)
  |
  v
serializer.data
  |
  v
DRF Response + JSON Renderer
  |
  v
HTTP 200 + JSON


-----------------

User

ProviderProfile

ServiceOffering

AvailabilitySlot

Booking

--------------

start_at : 10:00

end_at : 11:00

{

    "end_at" : "2026-12-13T09:00:00+03:30"

}


SELECT "booking_serviceoffering"."id", "booking_serviceoffering"."title", "booking_serviceoffering"."description", "booking_serviceoffering"."duration_minutes", "booking_serviceoffering"."price", "booking_serviceoffering"."is_active", "booking_serviceoffering"."created_at", "booking_serviceoffering"."provider_id" FROM "booking_serviceoffering" WHERE ("booking_serviceoffering"."is_active" AND "booking_serviceoffering"."provider_id" IS NOT NULL)

SELECT "booking_providerprofile"."id", "booking_providerprofile"."user_id", "booking_providerprofile"."bio", "booking_providerprofile"."is_verified" FROM "booking_providerprofile" WHERE "booking_providerprofile"."id" = 1
 LIMIT 21


SELECT "auth_user"."id", "auth_user"."password", "auth_user"."last_login", "auth_user"."is_superuser", "auth_user"."username", "auth_user"."first_name", "auth_user"."last_name", "auth_user"."email", "auth_user"."is_staff", "auth_user"."is_active", "auth_user"."date_joined" FROM "auth_user" WHERE "auth_user"."id" = 1 LIMIT 21SELECT "booking_serviceoffering"."id", "booking_serviceoffering"."title", "booking_serviceoffering"."description", "booking_serviceoffering"."duration_minutes", "booking_serviceoffering"."price", "booking_serviceoffering"."is_active", "booking_serviceoffering"."created_at", "booking_serviceoffering"."provider_id" FROM "booking_serviceoffering" WHERE ("booking_serviceoffering"."is_active" AND "booking_serviceoffering"."provider_id" IS NOT NULL)


SELECT "booking_providerprofile"."id", "booking_providerprofile"."user_id", "booking_providerprofile"."bio", "booking_providerprofile"."is_verified" FROM "booking_providerprofile" WHERE "booking_providerprofile"."id" = 1
 LIMIT 21


SELECT "auth_user"."id", "auth_user"."password", "auth_user"."last_login", "auth_user"."is_superuser", "auth_user"."username", "auth_user"."first_name", "auth_user"."last_name", "auth_user"."email", "auth_user"."is_staff", "auth_user"."is_active", "auth_user"."date_joined" FROM "auth_user" WHERE "auth_user"."id" = 1
 LIMIT 21



{
    "refresh": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoicmVmcmVzaCIsImV4cCI6MTgwMDE2Njc4MywiaWF0IjoxNzk3NTc0NzgzLCJqdGkiOiI0YjFlOGEyMzgwNWI0MDVlOWQ2YTk3MmU3YmFlYWUxYSIsInVzZXJfaWQiOiIzIn0.6PmW5sJBo0sN3dyXV5YW5Lwb3LNjJUAbTLjoUqQ9j1M",
    "access": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoiYWNjZXNzIiwiZXhwIjoxNzk3NTgwMTgzLCJpYXQiOjE3OTc1NzQ3ODMsImp0aSI6IjVlNzBkMGI4OTAyMDRjNDk4YTgyYTFlNTQ3MGZlZGQ4IiwidXNlcl9pZCI6IjMifQ.u2tXoBxHqcqzSBP_6SsbS8Ty7IKG99C2cBdpj1V9b0E"
}