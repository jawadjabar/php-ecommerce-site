<?php
include_once("header.php");
?>





            <!-- banner -->
            <section class="banner_main">
               <div class="container-fluid">
                  <div class="row d_flex">
                     <div class="col-md-5">
                        <div class="text-bg">
                           <h1>Computer and <br>laptop shop</h1>
                           <strong>First PHP Project</strong>
                           <span>E-Commerce Site 2024</span>
                           <!-- <a href="#">Buy Now</a> -->
                        </div>
                     </div>
                     <div class="col-md-7 padding_right1">
                        <div class="text-img">
                           <figure><img src="images/top_img.png" alt="#"/></figure>
                           <h3>01</h3>
                        </div>
                     </div>
                  </div>
               </div>
            </section>
     
      <!-- end banner -->
 
      <!-- best -->
      <div id="" class="best">
         <div class="container">
            <div class="row">
               <div class="col-md-12">
                  <div class="titlepage">
                     <h2>Best Selling Products </h2>
                     <span>Below are our best selling products, you can contact us to order one, or you can always visit our shop. You are always welcomed....</span>
                  </div>
               </div>
            </div>
            <div class="row">


<?php 
include_once("conn.php");
$sql = "select * from products";

$result = $conn->query($sql);

while ($row = $result->fetch_array(MYSQLI_ASSOC)){

?>

               <div class="col-md-4">
                  <div class="best_box">
                     <h4><?php echo $row['name']; ?></h4>
                     <p><?php echo $row['description']; ?></p>
                  </div>
               </div>




            <?php } ?>
            </div>
         </div>
      </div>
      <!-- end best -->
  
   
   


     <?php 
     include_once("footer.php");
     ?>