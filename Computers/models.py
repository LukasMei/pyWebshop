from django.db import models
from django.contrib.auth.models import User


class Computer(models.Model):
    BRANDS = [
        ('A', 'Apple'),
        ('H', 'HP'),
        ('M', 'Microsoft'),
        ('S', 'Sony'),
    ]

    TYPES = [
        ('D', 'Desktop'),
        ('L', 'Laptop'),
        ('N', 'Netbook'),
    ]

    OPERATING_SYSTEMS = [
        ('L', 'Linux'),
        ('M', 'MacOS'),
        ('W', 'Windows'),
    ]

    brand = models.CharField(max_length=1,
                            choices=BRANDS,
                            )
    type = models.CharField(max_length=1,
                            choices=TYPES,
                            )
    operating_system = models.CharField(max_length=1,
                            choices=OPERATING_SYSTEMS,
                            )
    memory = models.IntegerField()  # Must call function to take effect
    serial_number = models.CharField(max_length=50)
    user = models.ForeignKey(User,
                             on_delete=models.CASCADE,
                             related_name='computer_created_by',
                             related_query_name='computer_created_by',
                             )

    class Meta:
        ordering = ['type', 'brand', 'serial_number']
        verbose_name = 'Computer'
        verbose_name_plural = 'Computers'

    def get_upvotes(self):
        upvotes = Vote.objects.filter(up_or_down='U',
                                      computer=self)
        return upvotes

    def get_upvotes_count(self):
        return len(self.get_upvotes())

    def get_downvotes(self):
        downvotes = Vote.objects.filter(up_or_down='D',
                                        computer=self)
        return downvotes

    def get_downvotes_count(self):
        return len(self.get_downvotes())

    def vote(self, user, up_or_down):
        U_or_D = 'U'
        if up_or_down == 'down':
            U_or_D = 'D'
        vote = Vote.objects.create(up_or_down=U_or_D,
                                   user=user,
                                   computer=self
                                   )

    def __str__(self):
        return self.get_brand_display() + ' / ' + self.get_type_display()

    def __repr__(self):
        return self.get_brand_display() + ' / ' + self.get_type_display() + ' / ' + self.get_operating_system_display() + ' / ' + str(self.memory) + ' Gb'


class Comment(models.Model):
    text = models.TextField(max_length=500)
    timestamp = models.DateTimeField(auto_now_add=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    computer = models.ForeignKey(Computer, on_delete=models.CASCADE)

    class Meta:
        ordering = ['timestamp']
        verbose_name = 'Comment'
        verbose_name_plural = 'Comments'

    def get_comment_prefix(self):
        if len(self.text) > 50:
            return self.text[:50] + '...'
        else:
            return self.text

    def __str__(self):
        return self.get_comment_prefix() + ' (' + self.user.username + ')'

    def __repr__(self):
        return self.get_comment_prefix() + ' (' + self.user.username + ' / ' + str(self.timestamp) + ')'


class Vote(models.Model):
    VOTE_TYPES = [
        ('U', 'up'),
        ('D', 'down'),
    ]

    up_or_down = models.CharField(max_length=1,
                                  choices=VOTE_TYPES,
                                 )
    timestamp = models.DateTimeField(auto_now_add=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    computer = models.ForeignKey(Computer, on_delete=models.CASCADE)

    def __str__(self):
        return self.up_or_down + ' on ' + self.computer.serial_number + ' by ' + self.user.username
