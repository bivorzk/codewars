bool xorf(bool a, bool b)
{
    if ((a != b )&&( a || b == true ))
    {
      return true;
    }
  	else
      {
      return false;
    }
}