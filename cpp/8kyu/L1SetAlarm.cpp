bool set_alarm(const bool& employed,const bool& vacation){
  
  if (employed == true && vacation == true || employed == false)
    {
    return false;
  }
  else
    {
    return true; 
  }

}