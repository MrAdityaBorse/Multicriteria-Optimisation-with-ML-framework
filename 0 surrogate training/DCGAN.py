import numpy as np
from tqdm.notebook import tqdm
import tensorflow as tf
from tensorflow.keras.optimizers import Adam
from tensorflow.keras import backend as K
import os
import matplotlib.pyplot as plt
from IPython import display
import datetime
import time

class InstanceNormalization(tf.keras.layers.Layer):

  def __init__(self, epsilon=1e-5):
    super(InstanceNormalization, self).__init__()
    self.epsilon = epsilon

  def build(self, input_shape):
    self.scale = self.add_weight(
        name='scale',
        shape=input_shape[-1:],
        initializer=tf.random_normal_initializer(1., 0.02),
        trainable=True)

    self.offset = self.add_weight(
        name='offset',
        shape=input_shape[-1:],
        initializer='zeros',
        trainable=True)

  def call(self, x):
    mean, variance = tf.nn.moments(x, axes=[1, 2], keepdims=True)
    inv = tf.math.rsqrt(variance + self.epsilon)
    normalized = (x - mean) * inv
    return self.scale * normalized + self.offset
  
def Generator():
    
  inputs = tf.keras.layers.Input(shape=noise_dim,)
    
  x = tf.keras.layers.Dense(50, activation='leaky_relu', kernel_initializer='he_normal')(inputs)
  x = tf.keras.layers.Dense(40, activation='leaky_relu')(x)
  x = tf.keras.layers.Dense(30, activation='leaky_relu')(x)
  x = tf.keras.layers.Dense(20, activation='leaky_relu')(x)
  x = tf.keras.layers.Dense(10, activation='leaky_relu')(x)
  x = tf.keras.layers.Dense(10, activation='leaky_relu')(x)
  x = tf.keras.layers.Dense(5,  activation='linear')(x)

  return tf.keras.Model(inputs=inputs, outputs=x)

def Discriminator():

  initializer = tf.random_normal_initializer(0., 0.02)

  tar = tf.keras.layers.Input(shape=(10,), name='target_image')

  x = tf.keras.layers.Dense(5, activation='leaky_relu',kernel_initializer='truncated_normal')(tar)
  x = tf.keras.layers.Dense(10,  activation='leaky_relu')(x)
  x = tf.keras.layers.Dense(15,  activation='leaky_relu')(x)
  x = tf.keras.layers.Dense(10,  activation='leaky_relu')(x)
  x = tf.keras.layers.Dense(5,  activation='leaky_relu')(x)
  x = tf.keras.layers.Dense(1,  activation='sigmoid')(x)
  
  return tf.keras.Model(inputs=tar, outputs=x)

generator = Generator()
discriminator = Discriminator()

lrate = 1e-3
beta = 1.005

discriminator_optimizer = Adam(learning_rate=lrate)
generator_optimizer = Adam(learning_rate=lrate)

def learning_rate_decay(current_lr, decay_factor=beta):
    '''
        Calculate new learning rate using decay factor
    '''
    new_lr = max(current_lr / decay_factor, MIN_LR)
    return new_lr

def set_learning_rate(new_lr):
    '''
        Set new learning rate to optimizers
    '''
    K.set_value(D_optimizer.lr, new_lr)
    K.set_value(G_optimizer.lr, new_lr)


checkpoint_dir = './training_checkpoints'
checkpoint_prefix = os.path.join(checkpoint_dir, "ckpt")
checkpoint = tf.train.Checkpoint(generator_optimizer=generator_optimizer,
                                 discriminator_optimizer=discriminator_optimizer,
                                 generator=generator,
                                 discriminator=discriminator)


def gradient_penalty(discriminator, batch_size, real_images, fake_images):
        """Calculates the gradient penalty.

        This loss is calculated on an interpolated image
        and added to the discriminator loss.
        """
        # Get the interpolated image
        alpha = tf.random.normal([batch_size, 1,1,1], 0, 1.0)
        diff = fake_images - real_images
        interpolated = real_images + alpha * diff

        with tf.GradientTape() as gp_tape:
            gp_tape.watch(interpolated)
            # 1. Get the discriminator output for this interpolated image.
            pred = discriminator(interpolated, training=True)

        # 2. Calculate the gradients w.r.t to this interpolated image.
        grads = gp_tape.gradient(pred, [interpolated])[0]
        # 3. Calculate the norm of the gradients.
        norm = tf.sqrt(tf.reduce_sum(tf.square(grads)))
        gp = tf.reduce_mean((norm - 1.0) ** 2)
        return gp

loss_object = tf.keras.losses.BinaryCrossentropy()

from sklearn.metrics import mean_squared_error, mean_absolute_error

# def discriminator_lossp(disc_real_output, disc_generated_output, gp):
    
#   # WGAN Loss
#   total_disc_loss = tf.reduce_mean(disc_real_output)-tf.reduce_mean(disc_generated_output)
  
#   return total_disc_loss

def discriminator_lossp(disc_real_output, disc_generated_output, gp):
    
  real_loss = loss_object(tf.ones_like(disc_real_output), disc_real_output)

  generated_loss = loss_object(tf.zeros_like(disc_generated_output), disc_generated_output)  
    
  real_loss_l1 = mean_absolute_error(tf.ones_like(disc_real_output), disc_real_output)

  generated_loss_l1 = mean_squared_error(tf.zeros_like(disc_generated_output), disc_generated_output)

  total_disc_loss = (real_loss + generated_loss) #+ 0.1*(real_loss_l1+generated_loss_l1)

  # WGAN Loss
#   total_disc_loss = -k.mean(disc_real_output)+k.mean(disc_generated_output)+ 10 * gp

  return total_disc_loss

loss_objec = tf.keras.losses.BinaryCrossentropy()

def generator_loss(disc_generated_output, gen_output, target):
    
    gan_loss = loss_objec(tf.ones_like(disc_generated_output), disc_generated_output)

    # Mean absolute error
    l1_loss = mean_absolute_error(target , gen_output)

    total_gen_loss = gan_loss + 0.5*l1_loss

    return total_gen_loss, gan_loss, l1_loss

log_dir="logs/"

summary_writer = tf.summary.create_file_writer(
  log_dir + "fit/" + datetime.datetime.now().strftime("%Y%m%d-%H%M%S"))


def train_step(noise, target, step):
    
  with tf.GradientTape() as gen_tape, tf.GradientTape() as disc_tape:
    
    gen_output = generator(noise, training=True)
    
    disc_real_output = discriminator(target, training=True)
    disc_generated_output = discriminator(gen_output, training=True)
    
#     gp = gradient_penalty(discriminator, BATCH_SIZE,target,gen_output)
    
    disc_loss = discriminator_lossp(disc_real_output, disc_generated_output,10.0)

    gen_total_loss, gen_gan_loss, gen_l1_loss = generator_loss(disc_generated_output, gen_output, target)
  print(np.c_[gen_total_loss,disc_loss])

  generator_gradients = gen_tape.gradient(gen_total_loss,
                                          generator.trainable_variables)
  discriminator_gradients = disc_tape.gradient(disc_loss,
                                               discriminator.trainable_variables)

  generator_optimizer.apply_gradients(zip(generator_gradients,
                                          generator.trainable_variables))
  discriminator_optimizer.apply_gradients(zip(discriminator_gradients,
                                              discriminator.trainable_variables))

  with summary_writer.as_default():
    tf.summary.scalar('gen_total_loss', gen_total_loss, step=step//1000)
    tf.summary.scalar('gen_gan_loss', gen_gan_loss, step=step//1000)
    tf.summary.scalar('gen_l1_loss', gen_l1_loss, step=step//1000)
    tf.summary.scalar('disc_loss', disc_loss, step=step//1000)

def fit(train_ds, steps):
  loss = []
  for step, (target) in train_ds.repeat().take(steps).enumerate():
    start = time.time()
    batch = len(target)
    noise = tf.random.normal([batch, noise_dim],dtype=tf.float32,seed=step)
    
    train_step(noise, target, step)

    # Training step
    if (step+1) % 100 == 0:
        
      display.clear_output(wait=True)
      print ('Time for epoch {} is {} sec'.format(step + 1, time.time()-start))
      generated_output = generator(noise,training=False)
      generated_output = np.squeeze(np.squeeze(generated_output))
      print(np.c_[generated_output[0],target[0]])
      mse = mean_squared_error(generated_output, target)
      print(mse)
      loss.append(mse)
    # Save (checkpoint) the model every 5k steps
    
    if (step + 1) % 5000 == 0:
      checkpoint.save(file_prefix=checkpoint_prefix)