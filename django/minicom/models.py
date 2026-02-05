from django.db import models

class User(models.Model):
  email = models.EmailField(max_length=254)

  @classmethod
  def get_or_create_from_email(clazz, email):
    email = email.lower()
    try:
      return clazz.objects.get(email=email)
    except clazz.DoesNotExist:
      pass
    user = clazz(email=email)
    user.save()
    return user

  @classmethod
  def get_from_email(clazz, email):
    return clazz.objects.get(email=email)

  def unread_messages(self):
    return self.message_set.filter(is_read=False)

  def unread_count(self):
    return self.unread_messages().count()

  def __str__(self):
    return self.email


class Message(models.Model):
  SENDER_CHOICES = [
    ('ADMIN', 'Admin'),
    ('CUSTOMER', 'Customer'),
    ('AI', 'AI'),
  ]

  to_user = models.ForeignKey(User, on_delete=models.PROTECT)
  message = models.TextField()
  sender = models.CharField(max_length=10, choices=SENDER_CHOICES, default='ADMIN')
  is_read = models.BooleanField(default=False)
  timestamp = models.DateTimeField(auto_now_add=True)

  class Meta:
    ordering = ['timestamp']

  @classmethod
  def for_user_and_id(clazz, user, message_id):
    return clazz.objects.get(to_user=user, id=message_id)

  def mark_read(self):
    self.is_read = True
    self.save()

  def __str__(self):
    return "To={} From={} Read?={} Message={}".format(self.to_user, self.sender, self.is_read, self.message)


class Issue(models.Model):
  STATUS_CHOICES = [
    ('OPEN', 'Open'),
    ('IN_PROGRESS', 'In Progress'),
    ('RESOLVED', 'Resolved'),
  ]

  user = models.ForeignKey(User, on_delete=models.PROTECT, related_name='issues')
  issue_summary = models.TextField()
  conversation_summary = models.TextField()
  status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='OPEN')
  created_at = models.DateTimeField(auto_now_add=True)

  class Meta:
    ordering = ['-created_at']

  def __str__(self):
    return f"Issue #{self.id} - {self.user.email} - {self.status}"
